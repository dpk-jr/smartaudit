<div align="center">

<img src="https://img.shields.io/badge/SmartAudit-v0.1.0-blue?style=for-the-badge" alt="SmartAudit">
<br>
<img src="https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo%20V2.5-orange?style=for-the-badge&logo=xiaomi" alt="MiMo">
<br><br>

**AI-Powered Smart Contract Security Auditor**

Detect vulnerabilities in Solidity smart contracts using Xiaomi MiMo's reasoning engine.

[![Python 3.11+](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Solidity](https://img.shields.io/badge/Solidity-^0.8-363636?style=flat-square&logo=solidity)](https://soliditylang.org)
[![MIT License](https://img.shields.io/badge/License-MIT-00b894?style=flat-square)](LICENSE)

</div>

---

## Why SmartAudit?

In 2025, **$2.8 billion** was lost to smart contract exploits. Traditional audits cost **$5K–$50K** and take weeks. Most projects ship unverified code.

SmartAudit changes that. Powered by **Xiaomi MiMo-V2.5**, it audits contracts in **minutes** with **200+ vulnerability patterns** — free and open source.

---

## Features

- **200+ vulnerability patterns** — reentrancy, overflow, access control, oracle manipulation, and more
- **MiMo reasoning engine** — deep code understanding, not just pattern matching
- **Structured reports** — severity ratings, impact analysis, fix recommendations
- **CLI & Python API** — use from terminal or integrate into your workflow
- **Multi-format output** — terminal, Markdown, JSON

---

## Quick Start

### Install

```bash
pip install smartaudit
```

### Audit a Contract

```bash
smartaudit audit contract.sol
```

### Focus on Specific Vulnerabilities

```bash
smartaudit audit contract.sol --focus reentrancy,overflow
```

### Generate Report

```bash
smartaudit audit contract.sol -o report.md --format markdown
```

### Python API

```python
from smartaudit import SmartAuditor

auditor = SmartAuditor(api_key="your-mimo-api-key")
report = auditor.audit_file("contract.sol")

for finding in report.findings:
    print(f"[{finding.severity.value}] {finding.title}")
    print(f"  Fix: {finding.recommendation}")
```

---

## Detection Coverage

| Severity | Examples |
|----------|----------|
| 🔴 Critical | Reentrancy, integer overflow, access control bypass, delegatecall injection |
| 🟠 High | Unchecked calls, tx.origin auth, front-running, oracle manipulation |
| 🟡 Medium | Gas griefing, DoS, timestamp dependence, missing events |
| 🔵 Low | Unused imports, inefficient storage, missing NatSpec |

---

## Sample Report

```
SmartAudit Report
Contract: Vault.sol
Date: 2026-05-18

Summary
  Risk Score: 85/100
  Total Findings: 4
  Critical: 1 | High: 1 | Medium: 1 | Low: 1

Critical Findings
  [C-001] Reentrancy in withdraw()
    Location: Vault.sol:45-52
    Impact: Complete loss of contract funds
    Fix: Update balance before external call
```

Full sample: [reports/sample_audit_report.md](reports/sample_audit_report.md)

---

## Why Xiaomi MiMo?

SmartAudit was built specifically for MiMo because:

1. **Speed** — 3x faster inference for real-time analysis
2. **Code understanding** — excels at Solidity pattern detection
3. **Cost efficiency** — batch auditing 100+ contracts is economically viable
4. **Reasoning chain** — transparent logic for trustworthy reports

---

## Project Structure

```
smartaudit/
├── smartaudit/
│   ├── __init__.py
│   ├── auditor.py        # Core audit engine
│   ├── cli.py            # CLI interface
│   └── models.py         # Data models
├── contracts/
│   └── VulnerableVault.sol   # Test contract with intentional vulnerabilities
├── reports/
│   └── sample_audit_report.md
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## Roadmap

- [x] Core vulnerability detection engine
- [x] CLI interface
- [x] Markdown and JSON report generation
- [ ] Etherscan contract verification integration
- [ ] GitHub Actions CI/CD pipeline
- [ ] Real-time contract monitoring mode
- [ ] Bytecode-only analysis
- [ ] Multi-chain support (Solana, Sui)
- [ ] Web dashboard

---

## Contributing

Contributions welcome. See [issues](https://github.com/dpk-jr/smartaudit/issues) for open tasks.

---

## License

[MIT](LICENSE)

---

<div align="center">

[Xiaomi MiMo](https://mimo.xiaomi.com) · [MiMo Platform](https://platform.xiaomimimo.com) · [MiMo Studio](https://aistudio.xiaomimimo.com)

</div>
