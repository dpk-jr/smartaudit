"""SmartAudit - AI-Powered Smart Contract Security Auditor"""

__version__ = "0.1.0"
__author__ = "SmartAudit Team"

from .auditor import SmartAuditor
from .models import Finding, AuditReport, Severity

__all__ = ["SmartAuditor", "Finding", "AuditReport", "Severity"]
