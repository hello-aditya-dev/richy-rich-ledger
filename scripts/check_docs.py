#!/usr/bin/env python3
"""Documentation integrity checker for the Richy Rich planning repository.

Verifies that:
1. every required document exists;
2. every tracked Markdown file has an H1 heading and at least 40 words of
   content (templates under .github are exempt);
3. all relative links in Markdown resolve to real files;
4. no secret-shaped patterns appear in tracked files;
5. no leftover placeholder markers appear in tracked files.

Exit code is non-zero when any check fails. Run locally with:

    python scripts/check_docs.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

# Documents required at the current phase. Extend this manifest whenever a
# new stage of documents lands (see docs/context/CONTEXT_RECOVERY.md).
REQUIRED_FILES = [
    "README.md",
    "PROJECT_STATE.md",
    "MASTER_CONTEXT.md",
    "HANDOFF.md",
    "CHANGELOG.md",
    "DECISIONS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "LICENSE_DECISION.md",
    ".gitignore",
    "docs/context/SESSION_LOG.md",
    "docs/context/CONTEXT_RECOVERY.md",
    "docs/context/CURRENT_PRIORITIES.md",
    "docs/context/PENDING_DECISIONS.md",
    "docs/context/NEXT_CHAT_INSTRUCTIONS.md",
    "docs/context/CHAT_STARTER_PROMPT.md",
    "docs/context/FINAL_AUDIT.md",
    "docs/research/RESEARCH_INDEX.md",
    "docs/research/SOURCE_REGISTER.md",
    "docs/research/OPEN_QUESTIONS.md",
    "docs/product/PRODUCT_VISION.md",
    "docs/product/PRODUCT_REQUIREMENTS.md",
    "docs/product/TARGET_AUDIENCE.md",
    "docs/product/USER_PERSONAS.md",
    "docs/product/USER_JOURNEYS.md",
    "docs/product/COMPETITOR_ANALYSIS.md",
    "docs/product/FEATURE_CATALOG.md",
    "docs/product/MVP_SCOPE.md",
    "docs/product/PRODUCT_ROADMAP.md",
    "docs/product/SUCCESS_METRICS.md",
    "docs/features/DASHBOARD.md",
    "docs/features/ACCOUNTS.md",
    "docs/features/TRANSACTIONS.md",
    "docs/features/LEDGER.md",
    "docs/features/CATEGORIES_AND_TAGS.md",
    "docs/features/TRANSFERS.md",
    "docs/features/RECURRING_TRANSACTIONS.md",
    "docs/features/ANALYTICS.md",
    "docs/features/BUDGETING.md",
    "docs/features/REPORTS_AND_EXPORTS.md",
    "docs/features/MULTI_CURRENCY.md",
    "docs/features/NET_WORTH.md",
    "docs/features/SAVINGS_GOALS.md",
    "docs/features/SEARCH_AND_FILTERS.md",
    "docs/features/SECURITY_AND_PRIVACY.md",
    "docs/features/SETTINGS.md",
    "docs/design/DESIGN_PHILOSOPHY.md",
    "docs/design/DESIGN_REFERENCE_AUDIT.md",
    "docs/design/VISUAL_IDENTITY.md",
    "docs/design/DESIGN_SYSTEM_PLAN.md",
    "docs/design/INFORMATION_ARCHITECTURE.md",
    "docs/design/NAVIGATION_SPECIFICATION.md",
    "docs/design/INTERACTION_SPECIFICATION.md",
    "docs/design/ACCESSIBILITY.md",
    "docs/design/ANIMATION_GUIDELINES.md",
    "docs/architecture/SYSTEM_ARCHITECTURE.md",
    "docs/architecture/TECHNOLOGY_DECISIONS.md",
    "docs/architecture/DATA_ARCHITECTURE.md",
    "docs/architecture/DATABASE_SCHEMA.md",
    "docs/architecture/ACCOUNTING_ENGINE.md",
    "docs/architecture/TRANSACTION_LIFECYCLE.md",
    "docs/architecture/OFFLINE_FIRST_ARCHITECTURE.md",
    "docs/architecture/BACKUP_AND_RESTORATION.md",
    "docs/architecture/SECURITY_ARCHITECTURE.md",
    "docs/architecture/SYNCHRONISATION_PLAN.md",
    "docs/architecture/API_ARCHITECTURE.md",
    "docs/architecture/APPLICATION_STRUCTURE.md",
    "docs/architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md",
    "docs/design/SCREEN_SPECIFICATIONS.md",
    "docs/audits/PHASE_0_1_CRITICAL_AUDIT.md",
    "docs/audits/ACCOUNTING_VERIFICATION.md",
    "docs/audits/DATA_MODEL_VERIFICATION.md",
    "docs/audits/SECURITY_AND_NETWORK_REVIEW.md",
    "docs/audits/IMPLEMENTATION_READINESS.md",
    "docs/audits/INDEPENDENT_REVIEW.md",
    "docs/context/IMPLEMENTATION_BACKLOG.md",
    "docs/context/IMPLEMENTATION_STARTER_PROMPT.md",
    "scripts/verification/README.md",
    "docs/engineering/DEVELOPMENT_PREREQUISITES.md",
    "docs/engineering/IMPLEMENTATION_SEQUENCE.md",
    "docs/engineering/CODING_STANDARDS.md",
    "docs/engineering/TESTING_STRATEGY.md",
    "docs/engineering/PERFORMANCE_REQUIREMENTS.md",
    "docs/engineering/RELEASE_ENGINEERING.md",
    "docs/engineering/APK_DISTRIBUTION.md",
    "docs/engineering/TROUBLESHOOTING.md",
    "docs/business/BUSINESS_MODEL.md",
    "docs/business/MONETISATION.md",
    "docs/business/PRICING_STRATEGY.md",
    "docs/business/GO_TO_MARKET.md",
    "docs/business/LAUNCH_PLAN.md",
    "docs/business/CUSTOMER_ACQUISITION.md",
    "docs/business/SUPPORT_STRATEGY.md",
    "docs/business/LEGAL_AND_COMPLIANCE.md",
]

SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"-----BEGIN (RSA|EC|OPENSSH|PGP) PRIVATE KEY-----"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]

PLACEHOLDER_MARKERS = ["TODO", "FIXME", "TBD", "XXX", "【", "____"]

MD_LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)[^)]*\)")
CODE_FENCE = re.compile(r"```.*?```", re.DOTALL)

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def main() -> int:
    # 1. Required files exist.
    for rel in REQUIRED_FILES:
        if not (REPO_ROOT / rel).is_file():
            fail(f"missing required file: {rel}")

    md_files = [
        p for p in REPO_ROOT.rglob("*.md")
        if ".github" not in p.parts and p.is_file()
    ]

    for path in sorted(md_files):
        rel = path.relative_to(REPO_ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        without_fences = CODE_FENCE.sub("", text)

        # 2. H1 heading and minimum content.
        if not re.search(r"^#\s+\S", without_fences, re.MULTILINE):
            fail(f"{rel}: missing H1 heading")
        word_count = len(re.findall(r"[A-Za-z0-9₹$#\u00c0-\uffff]+", without_fences))
        if word_count < 40:
            fail(f"{rel}: only {word_count} words of content (minimum 40)")

        # 3. Internal relative links resolve.
        for match in MD_LINK.finditer(without_fences):
            target = match.group(1)
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if target.startswith("javascript:"):
                fail(f"{rel}: suspicious link target {target}")
                continue
            target_path = (path.parent / target.split("#")[0]).resolve()
            if not target_path.exists():
                fail(f"{rel}: broken internal link -> {target}")

        # 4. Secret-shaped patterns.
        for pattern in SECRET_PATTERNS:
            for m in pattern.finditer(without_fences):
                fail(f"{rel}: potential secret pattern {pattern.pattern!r} found")

        # 5. Placeholder markers.
        for marker in PLACEHOLDER_MARKERS:
            if marker in without_fences:
                fail(f"{rel}: leftover placeholder marker {marker!r}")

    if errors:
        print(f"DOCUMENTATION CHECK FAILED — {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"Documentation integrity OK: {len(REQUIRED_FILES)} required files, "
          f"{len(md_files)} Markdown documents checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
