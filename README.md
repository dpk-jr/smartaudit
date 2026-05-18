<![CDATA[<div align="center">

# 🔍 SmartAudit

**AI-Powered Smart Contract Security Auditor**

*Xiaomi MiMo-V2.5*

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Solidity](https://img.shields.io/badge/Solidity-0.8.x-363636?style=flat-square&logo=solidity&logoColor=white)](https://soliditylang.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![MiMo](https://img.shields.io/badge/Powered%20by-MiMo%20V2.5-orange?style=flat-square)](https://mimo.xiaomi.com)

</div>

---

## The Problem

**$2.8B** lost to smart contract exploits in 2025.

Manual audits cost **$5K–$50K** and take days. Most projects can't afford them.

## The Solution

SmartAudit uses **Xiaomi MiMo-V2.5** to audit smart contracts automatically — in minutes, not days.

- **200+ vulnerability patterns** detected
- **Detailed reports** with severity ratings and fix recommendations
- **CLI tool** for developers
- **API** for integration

---

## Quick Start

```bash
# Install
pip install smartaudit

# Audit a contract
smartaudit audit contract.sol

# Audit with focus
smartaudit audit contract.sol --focus reentrancy,overflow

# Generate markdown report
smartaudit audit contract.sol -o report.md --format markdown
```

### Python API

```python
from smartaudit import SmartAuditor

auditor = SmartAuditor(api_key="your-mimo-api-key")
report = auditor.audit_file("contract.sol")

for f in report.findings:
    print(f"[{f.severity.value.upper()}] {f.title}")
```

---

## What It Detects

**Critical** — Reentrancy, integer overflow, access control bypass

**High** — Unchecked calls, tx.origin, front-running, oracle manipulation

**Medium** — Gas griefing, DoS, timestamp dependence

**Low** — Unused imports, missing events, inefficient storage

---

## Sample Output

```
╔══════════════════════════════════════════════════════╗
║              SmartAudit Report                       ║
║              Contract: Vault.sol                     ║
╠══════════════════════════════════════════════════════╣

SUMMARY
  Total Findings: 4
  Critical: 1  High: 1  Medium: 1  Low: 1

CRITICAL
  [C-001] Reentrancy in withdraw()
  Location: Vault.sol:45-52
  Fix: Update balance before external call

════════════════════════════════════════════════════════
  Powered by Xiaomi MiMo-V2.5
```

---

## Why MiMo?

| Feature | MiMo | Others |
|---------|------|--------|
| Inference Speed | 3x faster | Baseline |
| Code Understanding | Excellent | Good |
| Batch Audit Cost | Low | High |
| Reasoning Transparency | Full | Partial |

---

## Project Structure

```
smartaudit/
├── smartaudit/
│   ├── __init__.py      # Package init
│   ├── auditor.py       # Core audit engine
│   ├── cli.py           # CLI interface
│   └── models.py        # Data models
├── contracts/
│   └── VulnerableVault.sol  # Test contract
├── reports/
│   └── sample_audit_report.md
├── pyproject.toml
├── LICENSE
└── README.md
```

---

## Roadmap

- [x] Core vulnerability detection
- [x] CLI interface
- [x] Markdown/JSON reports
- [ ] Etherscan integration
- [ ] GitHub CI/CD integration
- [ ] Real-time monitoring
- [ ] Bytecode analysis
- [ ] Multi-chain support (Solana, Sui)
- [ ] Web dashboard

---

## Links

- [MiMo Platform](https://platform.xiaomimimo.com)
- [MiMo Website](https://mimo.xiaomi.com)
- [MiMo Studio](https://aistudio.xiaomimimo.com)

---

<div align="center">

**Built with Xiaomi MiMo-V2.5**

</div>
]]>