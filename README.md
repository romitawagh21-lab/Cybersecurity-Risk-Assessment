# Cybersecurity Risk Assessment Tool

A beginner-friendly, menu-driven Python command-line tool that helps a small organization assess selected cybersecurity risks against business assets. It calculates a risk score, assigns a risk level, recommends a response priority and security control, and appends the assessment to a text report.

**Demo organization:** Vertex Business Solutions  
**Version:** 1.0  
**Language:** Python 3  
**Dependencies:** Python standard library only

## Features

- Choose from 10 predefined cybersecurity risks.
- Select from 5 organizational assets.
- Use baseline likelihood and impact values (each out of 5).
- Calculate the risk score using `Likelihood × Impact`.
- Classify the result as Low, Medium, High, or Critical.
- Display a recommended priority and security control.
- Append assessment details to `risk_report.txt`.
- Repeat assessments in one program session.

## Risks covered

Phishing, Weak Passwords, Malware, Data Leakage, Unauthorized Access, Unpatched Software, Insecure Wi-Fi, Insider Threat, Lack of Backups, and Social Engineering.

## Assets covered

Employee Laptops, Email Accounts, Customer Data, Financial Records, and Wi-Fi Network.

## Risk scoring

| Score | Level |
|---:|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

The program uses predefined baseline likelihood and impact values for each risk. These are illustrative starting estimates, not measurements of a real organization's environment. Review and adjust them before using the tool for an actual risk assessment.

## Requirements

- Python 3.x
- No third-party packages required.

## Run the tool

1. Clone or download this repository.
2. Open a terminal in the repository folder.
3. Run:

```bash
python src/risk_assessment.py
```

On some systems, use `python3` instead of `python`.

The tool creates/appends `risk_report.txt` in the current working directory from which it is run.

## Repository structure

```text
Cybersecurity-Risk-Assessment/
├── src/
│   └── risk_assessment.py
├── docs/
│   └── Project_Documentation.pdf
├── screenshots/
│   └── README.md
├── .gitignore
├── LICENSE
└── README.md
```

## Important limitations

- Likelihood and impact values are predefined in the source code; the user does not enter or dynamically calculate them.
- The tool uses a simple multiplication-based scoring model and fixed thresholds.
- Recommendations are predefined text mapped to each risk.
- The report is a plain text append-only log; it is not a database or a formally validated audit record.
- The tool does not scan systems, detect live threats, verify controls, or connect to SIEM/EDR platforms.

## Possible future enhancements

- Allow authorized users to customize likelihood and impact ratings.
- Add input validation and structured exception handling.
- Export reports to CSV or PDF.
- Add a graphical dashboard and risk visualization.
- Store assessments in SQLite with timestamps and filtering.
- Add configurable risk matrices and organization-specific control mappings.

## Project documentation

See [`docs/Project_Documentation.pdf`](docs/Project_Documentation.pdf) for the project overview, workflow, scoring method, features, limitations, and future scope.

## Author

Romita Wagh

## License

This project is shared under the MIT License. See [`LICENSE`](LICENSE).
