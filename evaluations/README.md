# 教学行为评估

按 [测试场景](test-cases)逐项在新对话运行。只给场景中的学生输入和必要证据，记录实际结果，用对应量表评分。使用隔离的课程副本，避免测试写进真实学习档案。跨客户端对比时固定同一份状态、题面和输入。

- [教学质量量表](rubrics/teaching-quality.md)
- [评分质量量表](rubrics/grading-quality.md)
- [首次本地校验报告](reports/v2-local-validation.md)

确定性状态检查与恢复可以运行 `python3 -m unittest discover -s tests -p 'test_state_manager.py'`。这里的模型测试场景供实际客户端执行；Python 测试验证规则及文件完整性。
