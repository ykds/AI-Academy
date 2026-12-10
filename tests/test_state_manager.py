"""在课程副本里验证晋级、评分与事务恢复。"""

from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import state_manager as manager


class StateManagerTests(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.course = Path(self.scratch.name) / "visual-design"
        shutil.copytree(ROOT / "courses/visual-design", self.course)

    def event(self, identity, kind, revision, **fields):
        return {
            "id": identity, "type": kind, "expected_revision": revision, "date": "2026-12-09",
            "evidence": ["assignments/01-02-practice.md"], "next_action": "核对下一项任务",
            **fields,
        }

    def submit(self):
        return manager.apply(self.course, manager.snapshot(self.course), self.event(
            "test-submit", "ASSIGNMENT_SUBMITTED", 0, task_id="02-02-B"
        ))

    def grade(self, core=True, answered=True, total=90):
        data = self.submit()
        score = {
            "items": [
                {"id": "q1", "max_points": 50, "points": 45, "answered": True},
                {"id": "q2", "max_points": 50, "points": 45 if answered else 0, "answered": answered},
            ],
            "total": total, "max_total": 100, "core_objectives_met": core,
        }
        return manager.apply(self.course, data, self.event(
            "test-grade", "ASSESSMENT_COMPLETED", 1, task_id="02-02-B",
            score=score, confirmed_required_items=["q1", "q2"]
        ))

    def test_existing_72_and_pending_remediation_block_advancement(self):
        data = manager.snapshot(self.course)
        self.assertEqual(data["state"]["assessment"]["latest_score"], 72)
        self.assertTrue(any("02-02-B" in issue for issue in manager.advancement_issues(data, True)))

    def test_90_with_core_gap_does_not_pass(self):
        data = self.grade(core=False)
        self.assertEqual(data["state"]["assessment"]["latest_score"], 90)
        self.assertFalse(data["state"]["assessment"]["passed"])
        self.assertTrue(manager.advancement_issues(data, True))

    def test_missing_answer_is_recorded(self):
        data = self.grade(answered=False, total=45)
        self.assertEqual(data["state"]["assessment"]["missing_required_items"], ["q2"])

    def test_invalid_total_leaves_the_previous_revision(self):
        with self.assertRaisesRegex(ValueError, "总分"):
            self.grade(total=80)
        self.assertEqual(manager.snapshot(self.course)["state"]["revision"], 1)
        self.assertEqual(len(manager.event_log(self.course)), 2)

    def test_completed_course_requires_confirmation_and_matching_route(self):
        data = self.grade()
        self.assertTrue(manager.advancement_issues(data, False))
        self.assertEqual(manager.advancement_issues(data, True), [])
        payload = self.event("test-next", "SECTION_STARTED", 2, section_id="unexpected",
                             lesson_id="01-02", lesson_title="测试章节", student_confirmed=True)
        with self.assertRaisesRegex(ValueError, "路线"):
            manager.apply(self.course, data, payload)
        payload["section_id"] = "01-02-03"
        saved = manager.apply(self.course, data, payload)
        self.assertEqual(saved["state"]["current_section"], "01-02-03")
        self.assertEqual(saved["state"]["status"], "learning")

    def test_interrupted_transaction_is_recovered_and_retry_is_idempotent(self):
        payload = self.event("test-interruption", "SESSION_ENDED", 0)
        write = manager.atomic_write

        def interrupt(path, content):
            if path.name == "pending-tasks.json":
                raise OSError("练习：写入中断")
            write(path, content)

        with patch.object(manager, "atomic_write", side_effect=interrupt):
            with self.assertRaises(OSError):
                manager.apply(self.course, manager.snapshot(self.course), payload)
        self.assertTrue((self.course / manager.JOURNAL).exists())
        with manager.locked(self.course):
            recovered = manager.snapshot(self.course)
            manager.apply(self.course, recovered, payload)
        self.assertEqual(recovered["state"]["revision"], 1)
        self.assertEqual(len(manager.event_log(self.course)), 2)
        self.assertTrue((self.course / "sessions/test-interruption.json").exists())

    def test_pokemon_has_no_exam_and_is_ready_for_confirmed_next(self):
        data = manager.snapshot(ROOT / "courses/pokemon")
        self.assertTrue(manager.exam_issues(data))
        self.assertEqual(manager.advancement_issues(data, True), [])

    def test_state_machine_rejects_teaching_over_an_open_assignment(self):
        event = self.event("test-teaching", "SECTION_TAUGHT", 0)
        with self.assertRaisesRegex(ValueError, "当前状态不支持事件"):
            manager.apply(self.course, manager.snapshot(self.course), event)
        self.assertEqual(manager.snapshot(self.course)["state"]["revision"], 0)

    def test_course_states_and_contract_use_the_state_machine_enums(self):
        contract = manager.read_json(ROOT / "schemas/course-state.schema.json")
        self.assertEqual(set(contract["properties"]["status"]["enum"]), set(manager.STATUS_LABEL))
        for course in (ROOT / "courses").iterdir():
            with self.subTest(course=course.name):
                data = manager.snapshot(course)
                self.assertTrue(set(contract["required"]).issubset(data["state"]))
                manager.validate(course, data)


if __name__ == "__main__":
    unittest.main()
