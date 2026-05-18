"""SmartAudit CLI interface."""

import argparse
import sys
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

from . import SmartAuditor
from .models import Severity


console = Console()


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="smartaudit",
        description="AI-Powered Smart Contract Security Auditor",
    )
    parser.add_argument("--version", action="version", version="SmartAudit 0.1.0")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Audit command
    audit_parser = subparsers.add_parser("audit", help="Audit a smart contract")
    audit_parser.add_argument("target", help="File path or contract address")
    audit_parser.add_argument("--chain", default="ethereum", help="Blockchain network")
    audit_parser.add_argument("--focus", help="Specific vulnerabilities to focus on (comma-separated)")
    audit_parser.add_argument("--output", "-o", help="Output file path")
    audit_parser.add_argument("--format", choices=["markdown", "json", "text"], default="text")
    audit_parser.add_argument("--api-key", help="MiMo API key")
    audit_parser.add_argument("--model", default="mimo-v2.5-pro", help="Model to use")

    args = parser.parse_args()

    if args.command == "audit":
        run_audit(args)
    else:
        parser.print_help()


def run_audit(args):
    """Run the audit command."""
    try:
        auditor = SmartAuditor(
            api_key=args.api_key,
            model=args.model,
        )

        focus = args.focus.split(",") if args.focus else None

        with console.status("[bold green]Analyzing contract...") as status:
            if Path(args.target).exists():
                report = auditor.audit_file(args.target, focus=focus)
            else:
                console.print("[red]File not found. For contract addresses, use --chain flag.")
                sys.exit(1)

        # Display results
        display_report(report, args.format, args.output)

    except Exception as e:
        console.print(f"[red]Error: {e}")
        sys.exit(1)


def display_report(report, format_type, output_file=None):
    """Display the audit report."""
    if format_type == "text":
        display_text_report(report)
    elif format_type == "markdown":
        content = generate_markdown_report(report)
        if output_file:
            Path(output_file).write_text(content)
            console.print(f"[green]Report saved to {output_file}")
        else:
            print(content)
    elif format_type == "json":
        import json
        content = json.dumps({
            "contract": report.contract_name,
            "timestamp": report.timestamp.isoformat(),
            "model": report.model_used,
            "duration": report.analysis_duration,
            "summary": {
                "total": report.total_findings,
                "critical": report.critical_count,
                "high": report.high_count,
                "medium": report.medium_count,
                "low": report.low_count,
                "risk_score": report.risk_score,
            },
            "findings": [
                {
                    "id": f.id,
                    "title": f.title,
                    "severity": f.severity.value,
                    "location": str(f.location),
                    "description": f.description,
                    "impact": f.impact,
                    "recommendation": f.recommendation,
                }
                for f in report.findings
            ],
        }, indent=2)
        if output_file:
            Path(output_file).write_text(content)
            console.print(f"[green]Report saved to {output_file}")
        else:
            print(content)


def display_text_report(report):
    """Display a formatted text report."""
    # Header
    console.print()
    console.print(Panel(
        f"[bold]SmartAudit Report[/bold]\n"
        f"Contract: {report.contract_name}\n"
        f"Date: {report.timestamp.strftime('%Y-%m-%d %H:%M')}\n"
        f"Model: {report.model_used}\n"
        f"Analysis Time: {report.analysis_duration:.1f}s",
        title="🔍 SmartAudit",
        border_style="blue",
    ))

    # Summary
    console.print()
    console.print("[bold]SUMMARY[/bold]")
    console.print(f"  Total Findings: {report.total_findings}")
    console.print(f"  Risk Score: {report.risk_score}/100")
    console.print()

    if not report.findings:
        console.print("[green]✅ No vulnerabilities found![/green]")
        return

    # Findings by severity
    for severity in Severity:
        findings = [f for f in report.findings if f.severity == severity]
        if not findings:
            continue

        table = Table(title=f"{severity.value.upper()} Findings")
        table.add_column("ID", style="cyan")
        table.add_column("Title", style="white")
        table.add_column("Location", style="yellow")

        for f in findings:
            table.add_row(f.id, f.title, str(f.location))

        console.print(table)

        # Details
        for f in findings:
            console.print()
            console.print(f"[bold]{f.id}: {f.title}[/bold]")
            console.print(f"  Location: {f.location}")
            console.print(f"  {f.description}")
            console.print(f"  Impact: {f.impact}")
            console.print(f"  [green]Fix: {f.recommendation}[/green]")


def generate_markdown_report(report) -> str:
    """Generate a markdown report."""
    lines = [
        f"# SmartAudit Report",
        f"",
        f"**Contract:** {report.contract_name}",
        f"**Date:** {report.timestamp.strftime('%Y-%m-%d %H:%M')}",
        f"**Model:** {report.model_used}",
        f"**Analysis Time:** {report.analysis_duration:.1f}s",
        f"",
        f"## Summary",
        f"",
        f"| Metric | Count |",
        f"|--------|-------|",
        f"| Critical | {report.critical_count} |",
        f"| High | {report.high_count} |",
        f"| Medium | {report.medium_count} |",
        f"| Low | {report.low_count} |",
        f"| **Total** | **{report.total_findings}** |",
        f"",
        f"**Risk Score:** {report.risk_score}/100",
        f"",
    ]

    if not report.findings:
        lines.append("## ✅ No Vulnerabilities Found")
        lines.append("")
        lines.append("No security issues were detected in this contract.")
    else:
        lines.append("## Findings")
        lines.append("")

        for f in report.findings:
            lines.extend([
                f"### {f.severity_emoji} {f.id}: {f.title}",
                f"",
                f"- **Severity:** {f.severity_label}",
                f"- **Location:** `{f.location}`",
                f"- **Confidence:** {f.confidence:.0%}",
                f"",
                f"**Description:**",
                f"{f.description}",
                f"",
                f"**Impact:**",
                f"{f.impact}",
                f"",
                f"**Recommendation:**",
                f"{f.recommendation}",
                f"",
            ])

            if f.code_snippet:
                lines.extend([
                    "**Vulnerable Code:**",
                    "```solidity",
                    f.code_snippet,
                    "```",
                    "",
                ])

            if f.fix_snippet:
                lines.extend([
                    "**Fixed Code:**",
                    "```solidity",
                    f.fix_snippet,
                    "```",
                    "",
                ])

            lines.append("---")
            lines.append("")

    lines.extend([
        "",
        "---",
        "",
        f"*Generated by SmartAudit v0.1.0 | Powered by Xiaomi MiMo-V2.5*",
    ])

    return "\n".join(lines)


if __name__ == "__main__":
    main()
