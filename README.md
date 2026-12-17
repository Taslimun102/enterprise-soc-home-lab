# Enterprise SOC Home Lab — Offline Detection & Triage
A reproducible SOC L1 training prototype. It analyzes **synthetic** endpoint/authentication records; does not claim deployment in an enterprise or a live SIEM.

## Run
Python 3.10+, no packages required.
```bash
python monitor.py
python -m unittest -v
```
## Workflow
Synthetic endpoint logs → normalized JSON → deterministic detection rules → alert queue → human analyst validation.
Investigate alert event IDs, source host and supporting records. Record chronology, confidence, alternative explanations, severity and escalation recommendation. A repeated failure pattern is a signal, not proof of compromise. Audit interruption requires confirmation with the system owner.
## Evidence
The fixture contains 7 records and 3 expected alerts. Test results and example output can be reproduced locally.
## Enterprise expansion
A future owned lab could import exported, sanitized Sysmon, Wazuh, Splunk or Microsoft Sentinel logs. This prototype does not integrate with those tools, execute remote actions or monitor arbitrary systems. Add time windows, account correlation and false-positive suppression before operational use.

## Maintenance and compatibility
The included code only uses the Python standard library. No external package services or API keys are required. Recommended versions are Python 3.11–3.13. The GitHub Actions workflow runs regression tests on pushes, pull requests, manual runs and a monthly schedule when Actions is enabled. Review failing tests and update the CI runner/action versions as needed. No indefinite compatibility guarantee is implied; re-test before upgrading Python.
