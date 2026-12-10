"""管理课程断点、待办、掌握证据及学习事件。"""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import tempfile


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,99}")
BLOCKING = {"open", "awaiting_confirmation", "submitted"}
# JSON is a valid YAML subset. The transition table needs no parser dependency.
STATE_MACHINE = json.loads((ROOT / "harness/state-machine.yaml").read_text(encoding="utf-8"))
STATUS_LABEL = STATE_MACHINE["statuses"]
COURSE_ALIASES = {
    "vocal-music": "music-vocals",
    "ai-video": "ai-video-production",
    "ai-self-media": "ai-content-creation",
}
MODE_LABEL = {"mastery": "正式掌握式", "interest": "娱乐学习", "project": "项目实操"}
FILES = {
    "state": "state/course-state.json",
    "mastery": "state/mastery.json",
    "tasks": "state/pending-tasks.json",
}
JOURNAL = "state/.pending-update.json"
EVENTS = "events/learning-events.jsonl"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=path.parent, delete=False
        ) as handle:
            temp_path = Path(handle.name)
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        temp_path.replace(path)
    finally:
        if temp_path:
            temp_path.unlink(missing_ok=True)


def recover(course):
    journal = course / JOURNAL
    if not journal.exists():
        return
    for name, content in read_json(journal).items():
        safe_path(course, name)
        atomic_write(course / name, content)
    journal.unlink()


@contextmanager
def locked(course):
    with (course / "state/.write.lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        recover(course)
        yield


def safe_path(course, reference):
    path = course / reference
    require(
        not Path(reference).is_absolute() and path.resolve().is_relative_to(course.resolve()),
        f"路径须位于课程内：{reference}",
    )
    return path


def snapshot(course):
    return {name: read_json(course / rel) for name, rel in FILES.items()}


def event_log(course):
    return [
        json.loads(line)
        for line in (course / EVENTS).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def validate(course, data):
    state, mastery, tasks = (data[key] for key in FILES)
    require(state["schema_version"] == "2.0" and state["course_id"] == course.name, "课程标识不一致")
    require(state["learning_mode"] in MODE_LABEL and state["status"] in STATUS_LABEL, "未知教学状态")
    require(all((course / name).is_file() for name in (
        "curriculum.md", "student-profile.md", "learning-progress.md", "assessments.md"
    )), "缺少课程档案")
    task_ids = [item["id"] for item in tasks]
    require(len(task_ids) == len(set(task_ids)), "待办编号重复")
    require(isinstance(mastery, list), "知识掌握记录须为数组")
    if state["learning_mode"] == "interest":
        require(state["assessment"] is None, "兴趣课程不启用考核")
        require(not any(item["required"] for item in tasks), "兴趣课程不含必交任务")


def blockers(state, tasks):
    return [task["id"] for task in tasks
            if task["required"] and task["status"] in BLOCKING]


def advancement_issues(data, confirmed):
    state = data["state"]
    issues = []
    if not confirmed:
        issues.append("缺少学生确认")
    if state["status"] != "completed":
        issues.append("当前课节尚未完成")
    if not state["next_section"]:
        issues.append("下一节编号尚未确认")
    open_ids = blockers(state, data["tasks"])
    if open_ids:
        issues.append("必要任务待完成：" + "、".join(open_ids))
    if state["learning_mode"] == "mastery":
        assessment = state["assessment"] or {}
        if not assessment.get("passed") or not assessment.get("core_objectives_met"):
            issues.append("考核或核心学习目标尚未通过")
    return issues


def exam_issues(data):
    if data["state"]["learning_mode"] == "interest":
        return ["兴趣课程采用案例讨论"]
    if data["state"]["status"] in {"not_started", "awaiting_confirmation"}:
        return ["先核实当前课节与考核范围"]
    return []


def find_task(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise ValueError(f"未找到任务：{task_id}")


def score_assessment(state, task, payload):
    score = payload["score"]
    require(isinstance(score, dict), "评分须提供对象")
    items = score["items"]
    require(isinstance(items, list) and items, "需要逐题评分")
    ids = [item["id"] for item in items]
    require(len(ids) == len(set(ids)), "评分题目重复")
    required = task.get("required_items", [])
    require(required and set(required).issubset(ids), "缺少已确认题目或必答题评分")
    for item in items:
        require(type(item["points"]) is int and type(item["max_points"]) is int
                and 0 <= item["points"] <= item["max_points"], "分项超出范围")
        require(type(item["answered"]) is bool, "逐题标记是否作答")
        require(item["answered"] or item["points"] == 0, "漏答题的得分须为零")
    require(sum(item["points"] for item in items) == score["total"], "分项得分与总分不符")
    require(sum(item["max_points"] for item in items) == score["max_total"] == 100,
            "分项满分应合计为百分制满分")
    require(type(score["core_objectives_met"]) is bool, "需要教师判断核心目标")
    minimum = state["assessment"]["passing_score"]
    all_required_answered = all(item["answered"] for item in items if item["id"] in required)
    return {
        "passing_score": minimum, "latest_score": score["total"],
        "core_objectives_met": score["core_objectives_met"],
        "passed": score["total"] >= minimum and score["core_objectives_met"] and all_required_answered,
        "missing_required_items": [
            item["id"] for item in items if item["id"] in required and not item["answered"]
        ],
    }


def transition(data, payload):
    state = data["state"]
    tasks = data["tasks"]
    kind = payload["type"]
    mode = state["learning_mode"]
    allowed_from = STATE_MACHINE["allowed_from"].get(kind)
    if allowed_from is not None:
        require(state["status"] in allowed_from, f"当前状态不支持事件：{kind}")

    if kind == "ASSIGNMENT_CREATED":
        task_id = payload["task_id"]
        require(mode != "interest", "兴趣课程使用参考案例")
        require(IDENTIFIER.fullmatch(task_id), "作业编号格式无效")
        require(not any(task["id"] == task_id for task in tasks), "任务编号已存在")
        required_items = payload.get("required_items", [])
        require(isinstance(required_items, list) and
                all(isinstance(item, str) and IDENTIFIER.fullmatch(item)
                    for item in required_items) and len(required_items) == len(set(required_items)),
                "必答题编号无效或重复")
        tasks.append({"id": task_id, "status": "open", "required": True,
                      "required_items": required_items, "evidence": payload["evidence"]})
        state.update(status="awaiting_submission", pending_assignment=task_id)

    elif kind == "ASSIGNMENT_SUBMITTED":
        task = find_task(tasks, payload["task_id"])
        require(task["status"] in {"open", "awaiting_confirmation"}, "该任务不能重复提交")
        task.update(status="submitted", submission_evidence=payload["evidence"])
        state["status"] = "awaiting_grading"

    elif kind == "ASSESSMENT_COMPLETED":
        require(mode == "mastery", "该课程不使用百分制晋级")
        task = find_task(tasks, payload["task_id"])
        require(task["status"] == "submitted", "必须先有真实提交")
        if not task.get("required_items"):
            item_ids = payload.get("confirmed_required_items", [])
            require(isinstance(item_ids, list) and
                    all(isinstance(item, str) and IDENTIFIER.fullmatch(item) for item in item_ids)
                    and len(item_ids) == len(set(item_ids)), "必答题编号无效或重复")
            task["required_items"] = item_ids
        assessment = score_assessment(state, task, payload)
        state["assessment"] = assessment
        task.update(status="graded", assessment_evidence=payload["evidence"])
        state["pending_assignment"] = None
        state["status"] = "completed" if assessment["passed"] else "awaiting_remedial_submission"

    elif kind == "TASK_COMPLETED":
        task = find_task(tasks, payload["task_id"])
        require(task["status"] in BLOCKING, "任务已经结束")
        require(not (mode == "mastery" and task.get("id") == state["pending_assignment"]),
                "当前正式作业须经过提交和评分")
        task.update(status="completed", completion_evidence=payload["evidence"])

    elif kind == "SECTION_TAUGHT":
        state["status"] = "learning"

    elif kind == "SECTION_COMPLETED":
        require(mode != "mastery", "正式课程的完成来自考核")
        require(not blockers(state, tasks), "仍有必要任务")
        state["status"] = "completed"

    elif kind == "SECTION_STARTED":
        issues = advancement_issues(data, payload.get("student_confirmed") is True)
        require(not issues, "；".join(issues))
        require(payload["section_id"] == state["next_section"], "目标节次与已确认路线不符")
        state.update(current_section=payload["section_id"], current_lesson=payload["lesson_id"],
                     current_stage=payload.get("stage_id", state["current_stage"]),
                     next_section=payload.get("following_section"), status="learning")
        if mode == "mastery":
            minimum = state["assessment"]["passing_score"]
            state["assessment"] = {
                "passing_score": minimum, "latest_score": None,
                "core_objectives_met": None, "passed": False,
            }

    elif kind == "KNOWLEDGE_VERIFIED":
        point = next((item for item in data["mastery"] if item["id"] == payload["point_id"]), None)
        require(point is not None, "未知知识点")
        require(payload["level"] in {"mastered", "basic", "to_verify", "not_studied"}, "无效掌握状态")
        point.update(level=payload["level"], evidence=payload["evidence"],
                     last_verified=payload["date"])

    else:
        require(kind == "SESSION_ENDED", "事件类型无效")

    action = payload.get("next_action")
    if kind != "KNOWLEDGE_VERIFIED":
        require(isinstance(action, str) and action.strip(), "需要明确下次学习动作")
        state["next_action"] = action
    state["advancement_allowed"] = not advancement_issues(data, confirmed=True)


def render_markdown(data):
    state = data["state"]
    rows = [
        ("教学模式", MODE_LABEL[state["learning_mode"]]),
        ("当前课次", f"{state['current_section']} · {state['lesson_title']}"),
        ("当前状态", STATUS_LABEL[state["status"]]),
        ("下次第一步", state.get("next_action_description", state["next_action"])),
        ("最近确认", f"{state['updated_at'][:10]} · [课程状态](state/course-state.json)"),
    ]
    table = ["| 字段 | 当前记录 |", "| --- | --- |"]
    for label, value in rows:
        cell = str(value).replace("|", "\\|").replace("\n", " ")
        table.append(f"| {label} | {cell} |")
    active = [f"- {task['id']} · {task['status']}" for task in data["tasks"] if task["status"] in BLOCKING]
    return "\n".join([
        "# 学习状态", "", *table, "", "## 未完成事项", "",
        *(active or ["- 暂无。"]), "", "## 已确认的证据与例外", "",
        "- [历史进度](learning-progress.md) · [考核档案](assessments.md) · [事件记录](events/learning-events.jsonl)", "",
    ])


def apply(course, data, payload):
    event_id = payload["id"]
    require(IDENTIFIER.fullmatch(event_id), "事件编号格式无效")
    events = event_log(course)
    prior = next((item for item in events if item["id"] == event_id), None)
    if prior:
        require(prior.get("input") == payload, "事件编号已用于另一项变更")
        return data

    state = data["state"]
    require(payload["expected_revision"] == state["revision"], "状态已变化，请重新读取")
    evidence = payload["evidence"]
    require(isinstance(evidence, list) and evidence and
            all(isinstance(item, str) and safe_path(course, item).is_file() for item in evidence),
            "需要课程内现有证据")
    datetime.fromisoformat(payload["date"])
    transition(data, payload)
    if payload["type"] == "SECTION_STARTED":
        require(isinstance(payload["lesson_title"], str) and payload["lesson_title"].strip(), "缺少课名")
        state["lesson_title"] = payload["lesson_title"]
    if payload["type"] != "KNOWLEDGE_VERIFIED":
        state.pop("next_action_description", None)
    state["updated_at"] = datetime.now(timezone.utc).isoformat()
    state["revision"] += 1
    validate(course, data)
    event = {
        "id": event_id, "type": payload["type"], "date": payload["date"],
        "revision": state["revision"], "section_id": state["current_section"],
        "evidence": evidence, "input": payload,
    }
    destinations = {rel: json_text(data[name]) for name, rel in FILES.items()}
    previous_events = (course / EVENTS).read_text(encoding="utf-8")
    separator = "" if not previous_events or previous_events.endswith("\n") else "\n"
    destinations[EVENTS] = previous_events + separator + json.dumps(event, ensure_ascii=False) + "\n"
    destinations["learning-state.md"] = render_markdown(data)
    if payload["type"] == "SESSION_ENDED":
        activities = payload.get("activities", [])
        unresolved = payload.get("unresolved_questions", [])
        require(all(isinstance(items, list) and all(isinstance(item, str) for item in items)
                    for items in (activities, unresolved)), "会话活动及疑问须为文本列表")
        relative = f"sessions/{event_id}.json"
        require(not (course / relative).exists(), "会话文件已存在")
        destinations[relative] = json_text({
            "session_id": event_id, "course_id": state["course_id"], "section_id": state["current_section"],
            "date": payload["date"], "status": "closed", "activities": activities,
            "unresolved_questions": unresolved, "next_action": state["next_action"], "evidence": evidence,
        })
    atomic_write(course / JOURNAL, json_text(destinations))
    recover(course)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("show", "check", "apply"):
        commands.add_parser(name).add_argument("course")
    commands.choices["check"].add_argument("action", choices=("next", "exam"))
    commands.choices["check"].add_argument("--confirmed", action="store_true")
    commands.choices["apply"].add_argument("payload", type=Path)
    args = parser.parse_args()
    try:
        name = COURSE_ALIASES.get(args.course, args.course)
        require(IDENTIFIER.fullmatch(name), "未知课程")
        course = ROOT / "courses" / name
        require((course / FILES["state"]).is_file(), f"未找到课程状态：{name}")
        with locked(course):
            data = snapshot(course)
            validate(course, data)
            if args.command == "check":
                issues = (advancement_issues(data, args.confirmed) if args.action == "next"
                          else exam_issues(data))
                print(json_text({"allowed": not issues, "reasons": issues}), end="")
                return 0 if not issues else 2
            if args.command == "apply":
                data = apply(course, data, read_json(args.payload))
            print(json_text(data), end="")
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"状态更新失败：{error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
