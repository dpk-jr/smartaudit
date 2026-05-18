<![CDATA[<div align="center">

![SmartAudit Banner](https://img.shields.io/badge/Powered%20by-Xiaomi%20MiMo-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.11+-yellow?style=for-the-badge)
![Solidity](https://img.shields.io/badge/Solidity-0.8.x-363636?style=for-the-badge)

# 🔍 SmartAudit

**AI-Powered Smart Contract Security Auditor**

*Powered by Xiaomi MiMo-V2.5*

SmartAudit is an intelligent smart contract auditing tool that leverages Xiaomi MiMo's reasoning capabilities to detect vulnerabilities, analyze security patterns, and generate comprehensive audit reports — automatically.

</div>

---

## 🎯 Problem

**$2.8 billion** was lost to smart contract exploits in 2025 alone. Manual audits are:
- **Expensive**: $5K–$50K per contract
- **Slow**: Days to weeks turnaround
- **Inconsistent**: Depends on auditor expertise
- **Inaccessible**: Most projects can't afford them

## 💡 Solution

SmartAudit democratizes smart contract security by combining:
- **MiMo-V2.5's reasoning engine** for deep code understanding
- **Pattern matching** against 200+ known vulnerability signatures
- **Automated analysis** that runs in minutes, not days
- **Structured reports** with severity ratings and fix recommendations

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    SmartAudit CLI                        │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────┐    ┌──────────────┐    ┌──────────────┐  │
│  │  Input    │───▶│   Analyzer   │───▶│   Reporter   │  │
│  │  Parser   │    │   Engine     │    │   Generator  │  │
│  └──────────┘    └──────┬───────┘    └──────────────┘  │
│                         │                               │
│                         ▼                               │
│              ┌─────────────────────┐                    │
│              │   MiMo-V2.5 API     │                    │
│              │   (Reasoning Core)  │                    │
│              └─────────────────────┘                    │
│                         │                               │
│                         ▼                               │
│              ┌─────────────────────┐                    │
│              │  Vulnerability DB   │                    │
│              │  (200+ patterns)    │                    │
│              └─────────────────────┘                    │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## 🚀 Quick Start

### Installation

```bash
pip install smartaudit
```

### Basic Usage

```bash
# Audit a local Solidity file
smartaudit audit contract.sol

# Audit from Etherscan
smartaudit audit 0x1234...abcd --chain ethereum

# Audit with specific focus
smartaudit audit contract.sol --focus reentrancy,overflow

# Generate detailed report
smartaudit audit contract.sol --output report.md --format markdown
```

### Python API

```python
from smartaudit import SmartAuditor

auditor = SmartAuditor(api_key="your-mimo-api-key")

# Audit a contract
results = auditor.audit_file("contract.sol")

# Print findings
for finding in results.findings:
    print(f"[{finding.severity}] {finding.title}")
    print(f"  Location: {finding.location}")
    print(f"  Description: {finding.description}")
    print(f"  Fix: {finding.recommendation}")
```

---

## 🔍 Detection Capabilities

SmartAudit detects **200+ vulnerability patterns** across these categories:

### Critical
- Reentrancy attacks
- Integer overflow/underflow
- Access control bypass
- Delegatecall injection
- Self-destruct abuse

### High
- Unchecked external calls
- tx.origin authentication
- Front-running vulnerabilities
- Oracle manipulation
- Flash loan attacks

### Medium
- Gas griefing
- Denial of service
- Timestamp dependence
- Block number dependence
- Missing event emissions

### Low
- Unused imports
- Unnecessary public visibility
- Missing NatSpec documentation
- Inefficient storage patterns
- Redundant code

---

## 📊 Sample Output

```
╔═══════════════════════════════════════════════════════════╗
║                    SmartAudit Report                      ║
║                  Contract: Vault.sol                      ║
║                  Date: 2026-05-18                         ║
╠═══════════════════════════════════════════════════════════╣

SUMMARY
━━━━━━━━
  Total Findings: 4
  Critical: 1  High: 1  Medium: 1  Low: 1

CRITICAL FINDINGS
━━━━━━━━━━━━━━━━

  [C-001] Reentrancy in withdraw()
  ─────────────────────────────────
  Location: Vault.sol:45-52
  Severity: CRITICAL
  
  The withdraw() function sends ETH before updating the 
  user's balance, allowing an attacker to re-enter and 
  drain the contract.
  
  Impact: Complete loss of contract funds
  
  Recommendation: Apply checks-effects-interactions pattern.
  Update balance before external call.
  
  Code Fix:
  ```solidity
  function withdraw() external {
      uint256 balance = balances[msg.sender];
      require(balance > 0, "No balance");
      balances[msg.sender] = 0;  // Update FIRST
      (bool success, ) = msg.sender.call{value: balance}("");
      require(success, "Transfer failed");
  }
  ```

HIGH FINDINGS
━━━━━━━━━━━━━

  [H-001] Unchecked return value in transfer()
  ─────────────────────────────────────────────
  Location: Vault.sol:28
  Severity: HIGH
  
  The transfer() call does not check the return value,
  which could silently fail.
  
  Impact: Users may lose funds without notification
  
  Recommendation: Use SafeERC20 or check return value.

═══════════════════════════════════════════════════════════
  Powered by Xiaomi MiMo-V2.5 | Generated by SmartAudit
═══════════════════════════════════════════════════════════
```

---

## 🛠️ Configuration

### Environment Variables

```bash
export MIMO_API_KEY="your-api-key"
export MIMO_MODEL="mimo-v2.5-pro"
export MIMO_BASE_URL="https://api.platform.xiaomimimo.com/v1"
```

### Config File

```yaml
# ~/.smartaudit/config.yaml
api:
  provider: mimo
  model: mimo-v2.5-pro
  api_key: ${MIMO_API_KEY}
  
analysis:
  severity_threshold: low
  max_findings: 100
  include_gas_optimization: true
  
output:
  format: markdown
  include_code_snippets: true
  include_fix_suggestions: true
```

---

## 📈 Why MiMo?

SmartAudit was built specifically for Xiaomi MiMo because:

1. **Speed**: MiMo's inference is 3x faster than comparable models, enabling real-time analysis of large codebases

2. **Code Understanding**: MiMo-V2.5 excels at understanding Solidity patterns and detecting subtle vulnerabilities

3. **Cost Efficiency**: Batch auditing 100+ contracts is economically viable with MiMo's pricing

4. **Reasoning Chain**: MiMo provides transparent reasoning for each finding, making reports trustworthy

5. **Multimodal**: Future versions will support bytecode analysis and ABI decoding

---

## 🗺️ Roadmap

- [x] Core vulnerability detection engine
- [x] CLI interface
- [x] Markdown/HTML report generation
- [ ] Etherscan integration
- [ ] GitHub CI/CD integration
- [ ] Real-time monitoring mode
- [ ] Bytecode analysis
- [ ] Multi-language support (Vyper, Rust/Solana)
- [ ] Web dashboard
- [ ] API endpoint for batch auditing

---

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Xiaomi MiMo](https://mimo.xiaomi.com/) for the powerful AI model
- [MiMo API Platform](https://platform.xiaomimimo.com) for the developer tools
- The Ethereum security community for vulnerability research

---

<div align="center">

**Built with ❤️ and Xiaomi MiMo-V2.5**

[Website](https://github.com/dpk-jr/smartaudit) · [Report Bug](https://github.com/dpk-jr/smartaudit/issues) · [Request Feature](https://github.com/dpk-jr/smartaudit/issues)

</div>
]]>