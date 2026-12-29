# 29 December 2026

| Topic | Program | Run it |
| --- | --- | --- |
| Quantum | Finds old Qiskit lines that fail on your version | `cd quantum && pip install -r requirements.txt && python old_qiskit_calls.py` |
| Quantum | A Bell state that runs on Qiskit 2.x | `python bell_state.py` |
| Agentic AI | Re-runs small tasks before you upgrade a coding agent (needs `pytest`) | `cd agentic-ai && AGENT="your-agent-command" ./golden.sh` |
| Cybersecurity | Lists agent skills worth a manual read | `cd cybersecurity && python check_agent_skills.py` |

## Sources

- Quantum: [QVerBench and QVerLink coverage](https://quantumcomputingreport.com/researchers-release-qverbench-and-qverlink-to-automate-qiskit-code-migration-across-breaking-sdk-versions/)
- Agentic AI: [Coding agent releases, December 2026](https://tesseract.dev/reports/coding-agents/month/2026-12/)
- Cybersecurity: [JFrog on LeaderboardCoup](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
