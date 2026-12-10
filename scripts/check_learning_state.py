"""检查 AI-Academy 各课程的状态字段及本地证据链接。"""

from pathlib import Path
import re
import sys


FIELDS = ("教学模式", "当前课次", "当前状态", "下次第一步", "最近确认")
STATUSES = {"未开始", "学习中", "待提交", "待批改", "巩固中", "待确认", "当前课结束"}
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\n]+)\)")


def inspect_state(path):
    try:
        content = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        return [f"无法读取状态文件：{error}"]

    issues = []
    fields = {}
    for line in content.splitlines():
        if not line.startswith("|") or not line.endswith("|"):
            continue
        name, separator, value = line[1:-1].partition("|")
        name = name.strip()
        if separator and name in FIELDS:
            if name in fields:
                issues.append(f"字段重复：{name}")
            fields[name] = value.strip()

    for name in FIELDS:
        if not fields.get(name):
            issues.append(f"字段为空或未填写：{name}")
    if fields.get("当前状态") and fields["当前状态"] not in STATUSES:
        issues.append(f"状态值未定义：{fields['当前状态']}")

    for heading in ("未完成事项", "已确认的证据与例外"):
        if f"## {heading}" not in content.splitlines():
            issues.append(f"缺少段落：{heading}")
    for target in LINK.findall(content):
        local_path = target.split("#", 1)[0]
        if local_path and "://" not in local_path and not (path.parent / local_path).is_file():
            issues.append(f"本地证据链接不存在：{target}")
    return issues


def main():
    root = Path(__file__).resolve().parents[1]
    courses = sorted(path for path in (root / "courses").iterdir() if path.is_dir())
    failed = False
    for course in courses:
        for issue in inspect_state(course / "learning-state.md"):
            print(f"{course.name}：{issue}", file=sys.stderr)
            failed = True
    if not failed:
        print(f"{len(courses)} 门课程的状态字段和链接通过检查。")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
