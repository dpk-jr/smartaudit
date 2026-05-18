"""Core SmartAudit auditor powered by MiMo."""

import os
import json
import time
from pathlib import Path
from typing import Optional
import httpx

from .models import Finding, AuditReport, Severity, Location


class SmartAuditor:
    """AI-powered smart contract auditor using Xiaomi MiMo."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "mimo-v2.5-pro",
        base_url: str = "https://api.platform.xiaomimimo.com/v1",
    ):
        self.api_key = api_key or os.getenv("MIMO_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key required. Set MIMO_API_KEY or pass api_key parameter."
            )
        self.model = model
        self.base_url = base_url
        self.client = httpx.Client(timeout=120.0)

    def audit_file(self, file_path: str, focus: Optional[list[str]] = None) -> AuditReport:
        """Audit a Solidity file."""
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        source_code = path.read_text()
        contract_name = path.stem

        return self._analyze(source_code, contract_name, focus=focus)

    def audit_source(self, source_code: str, contract_name: str = "Unknown") -> AuditReport:
        """Audit Solidity source code directly."""
        return self._analyze(source_code, contract_name)

    def _analyze(
        self,
        source_code: str,
        contract_name: str,
        focus: Optional[list[str]] = None,
    ) -> AuditReport:
        """Run MiMo-powered analysis on source code."""
        start_time = time.time()

        prompt = self._build_analysis_prompt(source_code, focus)
        response = self._call_mimo(prompt)
        findings = self._parse_findings(response, contract_name)

        duration = time.time() - start_time

        return AuditReport(
            contract_name=contract_name,
            contract_address=None,
            chain=None,
            findings=findings,
            model_used=self.model,
            analysis_duration=duration,
        )

    def _build_analysis_prompt(self, source_code: str, focus: Optional[list[str]] = None) -> str:
        """Build the analysis prompt for MiMo."""
        focus_instruction = ""
        if focus:
            focus_instruction = f"\nFocus specifically on: {', '.join(focus)}"

        return f"""You are an expert smart contract security auditor. Analyze the following Solidity code for vulnerabilities.

For each vulnerability found, respond in this EXACT JSON format (one object per line):
{{"id": "X-001", "title": "Short title", "severity": "critical|high|medium|low|info", "file": "contract.sol", "line_start": 1, "line_end": 5, "description": "Detailed description", "impact": "What could happen", "recommendation": "How to fix", "code_snippet": "vulnerable code", "fix_snippet": "fixed code", "cwe_id": "CWE-XXX"}}

Check for:
- Reentrancy vulnerabilities
- Integer overflow/underflow
- Access control issues
- Unchecked external calls
- tx.origin usage
- Front-running vulnerabilities
- Oracle manipulation
- Flash loan attack vectors
- Gas griefing
- Denial of service
- Timestamp dependence
- Missing event emissions
- Inefficient storage patterns
- Any other security issues
{focus_instruction}

Solidity Source Code:
```solidity
{source_code}
```

Respond ONLY with JSON objects, one per line. If no vulnerabilities found, respond with an empty array: []"""

    def _call_mimo(self, prompt: str) -> str:
        """Call MiMo API."""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are a smart contract security expert."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.1,
            "max_tokens": 4096,
        }

        response = self.client.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload,
        )
        response.raise_for_status()

        data = response.json()
        return data["choices"][0]["message"]["content"]

    def _parse_findings(self, response: str, contract_name: str) -> list[Finding]:
        """Parse MiMo response into Finding objects."""
        findings = []

        # Try multiple parsing strategies
        # Strategy 1: Try parsing the whole response as JSON array
        try:
            data = json.loads(response.strip())
            if isinstance(data, list):
                items = data
            else:
                items = [data]
        except json.JSONDecodeError:
            items = []

        # Strategy 2: Extract JSON objects using json.JSONDecoder
        if not items:
            decoder = json.JSONDecoder()
            pos = 0
            while pos < len(response):
                try:
                    # Skip whitespace
                    while pos < len(response) and response[pos] in ' \t\n\r':
                        pos += 1
                    if pos >= len(response):
                        break
                    # Try to decode from this position
                    obj, end_idx = decoder.raw_decode(response, pos)
                    if isinstance(obj, dict):
                        items.append(obj)
                    pos += end_idx
                except json.JSONDecodeError:
                    pos += 1

        # Process found items
        for data in items:
            try:
                if not isinstance(data, dict):
                    continue
                if not all(k in data for k in ["id", "title", "severity"]):
                    continue

                severity_map = {
                    "critical": Severity.CRITICAL,
                    "high": Severity.HIGH,
                    "medium": Severity.MEDIUM,
                    "low": Severity.LOW,
                    "info": Severity.INFORMATIONAL,
                }

                finding = Finding(
                    id=data["id"],
                    title=data["title"],
                    severity=severity_map.get(data["severity"].lower(), Severity.MEDIUM),
                    location=Location(
                        file=data.get("file", contract_name),
                        line_start=data.get("line_start", 0),
                        line_end=data.get("line_end", 0),
                    ),
                    description=data.get("description", ""),
                    impact=data.get("impact", ""),
                    recommendation=data.get("recommendation", ""),
                    code_snippet=data.get("code_snippet"),
                    fix_snippet=data.get("fix_snippet"),
                    cwe_id=data.get("cwe_id"),
                )
                findings.append(finding)

            except (KeyError, AttributeError):
                continue

        # Sort by severity
        severity_order = {
            Severity.CRITICAL: 0,
            Severity.HIGH: 1,
            Severity.MEDIUM: 2,
            Severity.LOW: 3,
            Severity.INFORMATIONAL: 4,
        }
        findings.sort(key=lambda f: severity_order[f.severity])

        return findings
