"""Data models for SmartAudit."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
from datetime import datetime


class Severity(Enum):
    """Vulnerability severity levels."""
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFORMATIONAL = "info"


@dataclass
class Location:
    """Location of a finding in source code."""
    file: str
    line_start: int
    line_end: int
    column: Optional[int] = None

    def __str__(self) -> str:
        if self.line_start == self.line_end:
            return f"{self.file}:{self.line_start}"
        return f"{self.file}:{self.line_start}-{self.line_end}"


@dataclass
class Finding:
    """A single security finding."""
    id: str
    title: str
    severity: Severity
    location: Location
    description: str
    impact: str
    recommendation: str
    code_snippet: Optional[str] = None
    fix_snippet: Optional[str] = None
    confidence: float = 0.95
    cwe_id: Optional[str] = None
    references: list[str] = field(default_factory=list)

    @property
    def severity_emoji(self) -> str:
        return {
            Severity.CRITICAL: "🔴",
            Severity.HIGH: "🟠",
            Severity.MEDIUM: "🟡",
            Severity.LOW: "🔵",
            Severity.INFORMATIONAL: "⚪",
        }[self.severity]

    @property
    def severity_label(self) -> str:
        return self.severity.value.upper()


@dataclass
class AuditReport:
    """Complete audit report for a contract."""
    contract_name: str
    contract_address: Optional[str]
    chain: Optional[str]
    findings: list[Finding]
    timestamp: datetime = field(default_factory=datetime.now)
    model_used: str = "mimo-v2.5-pro"
    analysis_duration: float = 0.0

    @property
    def total_findings(self) -> int:
        return len(self.findings)

    @property
    def critical_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == Severity.CRITICAL)

    @property
    def high_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == Severity.HIGH)

    @property
    def medium_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == Severity.MEDIUM)

    @property
    def low_count(self) -> int:
        return sum(1 for f in self.findings if f.severity == Severity.LOW)

    @property
    def risk_score(self) -> int:
        """Calculate risk score (0-100)."""
        score = 0
        for f in self.findings:
            if f.severity == Severity.CRITICAL:
                score += 25
            elif f.severity == Severity.HIGH:
                score += 15
            elif f.severity == Severity.MEDIUM:
                score += 8
            elif f.severity == Severity.LOW:
                score += 3
        return min(score, 100)

    @property
    def summary(self) -> str:
        return (
            f"Total: {self.total_findings} | "
            f"Critical: {self.critical_count} | "
            f"High: {self.high_count} | "
            f"Medium: {self.medium_count} | "
            f"Low: {self.low_count}"
        )
