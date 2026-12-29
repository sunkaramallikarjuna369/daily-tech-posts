# 30 December 2026

| Topic | Program | Run it |
| --- | --- | --- |
| Cloud data | Prints the UNDROP statements for a dropped Databricks catalog, in order | `python cloud-data/undrop_plan.py cloud-data/sample_inventory.csv` |
| Quantum | Shows why a lost qubit is easier to fix than a flipped one | `python quantum/lost_or_flipped.py` |
| Agentic AI | Compares one agent with several on the same tasks | `python agentic-ai/one_or_many.py agentic-ai/sample_results.csv` |
| Cybersecurity | Lists Ansible collections installed since 7 December | `python cybersecurity/check_galaxy_installs.py` |

All four use only the Python standard library.

## Limits

- **Cloud data:** `undrop_plan.py` was run on the sample file. The SQL it prints, and `inventory.sql`, have **not** been run on a Databricks workspace. Try them on a test catalog first. `UNDROP CATALOG` and `UNDROP SCHEMA` restore the container only, views, functions and models cannot be undropped, the default window is 7 days, and recovery is not guaranteed.
- **Quantum:** a classical toy model, not a quantum simulation and not the decoder from the paper.
- **Agentic AI:** `sample_results.csv` is made-up data that shows the format. The interval only covers the tasks you tested.
- **Cybersecurity:** tested with collections built and installed locally with ansible-core. Dates come from the files on disk. A listed collection is not known to be bad, and an empty list is not an all-clear.

## Sources

- Cloud data: [December 2026 release notes](https://docs.databricks.com/aws/en/release-notes/product/2026/december), [UNDROP CATALOG](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-ddl-undrop-catalog), [object lifecycle](https://docs.databricks.com/aws/en/data-governance/unity-catalog/object-storage-lifecycle)
- Quantum: [The Quantum Insider](https://thequantuminsider.com/2026/12/29/error-correction-method-cuts-impact-of-atom-loss-in-quantum-computing-simulations), reporting on [arXiv 2612.40386](https://arxiv.org/abs/2612.40386)
- Agentic AI: [What Do Additional Agents Buy?](https://arxiv.org/abs/2612.28759)
- Cybersecurity: [StepSecurity investigation](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)
