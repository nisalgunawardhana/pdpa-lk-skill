#!/usr/bin/env python3
"""Inventory a project for privacy-relevant signals.

Read-only and standard library only. Output is file:line pointers plus the
matched keyword or rule name. Line contents are never printed, so secrets and
personal data in the project do not end up in the output.

Usage: python3 -I scan_project.py <project_root> [--max-hits N] [--json]
"""
import argparse
import json
import os
import re
import sys
from collections import defaultdict

SKIP_DIRS = {
    ".git", ".hg", ".svn", "node_modules", "vendor", "bower_components", "dist", "build", "out",
    ".next", ".nuxt", ".svelte-kit", "target", "bin", "obj", ".gradle", "Pods", "DerivedData",
    "coverage", ".venv", "venv", "env", "__pycache__", ".terraform", ".cache", ".idea", ".vscode",
}
SKIP_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml", "composer.lock", "Gemfile.lock",
    "poetry.lock", "Cargo.lock", "go.sum", "Podfile.lock", "pubspec.lock",
    "pdpa-lk-audit-report.md",
}
TEXT_EXT = {
    ".py", ".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".java", ".kt", ".kts", ".swift", ".dart",
    ".go", ".rb", ".php", ".cs", ".rs", ".scala", ".c", ".cpp", ".h", ".m", ".sql", ".prisma",
    ".graphql", ".proto", ".html", ".htm", ".vue", ".svelte", ".astro", ".ejs", ".hbs", ".erb",
    ".twig", ".cshtml", ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".conf", ".properties",
    ".xml", ".plist", ".gradle", ".tf", ".md", ".mdx", ".txt", ".env", ".csv", ".sh", ".rules",
}
DATA_EXT = {".sql", ".csv", ".sqlite", ".db", ".dump", ".bak", ".xlsx", ".parquet"}
MANIFESTS = {
    "package.json", "requirements.txt", "pyproject.toml", "Pipfile", "composer.json", "Gemfile",
    "go.mod", "pom.xml", "build.gradle", "build.gradle.kts", "pubspec.yaml", "Podfile", "Cargo.toml",
}
CODE_EXT = TEXT_EXT - {".md", ".mdx", ".txt", ".csv"}
MAX_BYTES = 1_000_000
MAX_FILES = 20_000


def words(*alternatives):
    """Match identifier-style terms, so user_email and userEmail both hit."""
    return re.compile(
        r"(?:(?<![A-Za-z])|(?<=[a-z])(?=[A-Z]))(?i:" + "|".join(alternatives) + r")(?=s?(?![a-z]))"
    )


FIELD_RULES = {
    "personal_data": {
        "email": words("e[-_]?mail"),
        "phone": words("phone(?:[-_]?(?:no|number))?", "mobile(?:[-_]?(?:no|number))", "msisdn", "whatsapp"),
        "national_id": words("nic(?:[-_]?(?:no|number))?", "national[-_]?id(?:entity)?(?:[-_]?(?:no|number))?", "passport", "driving[-_]?licen[cs]e"),
        "name": words("first[-_]?name", "last[-_]?name", "full[-_]?name", "surname"),
        "birth_date_age": words("dob", "date[-_]?of[-_]?birth", "birth[-_]?(?:date|day)", "birthday"),
        "address": words("home[-_]?address", "street[-_]?address", "postal[-_]?(?:code|address)", "address[-_]?line[-_]?\\d?"),
        "location": words("latitude", "longitude", "geo[-_]?location", "geolocation"),
        "online_identifier": words("ip[-_]?addr(?:ess)?", "device[-_]?id", "advertising[-_]?id", "fingerprintjs"),
        "financial": words("card[-_]?number", "cvv", "iban", "bank[-_]?account", "account[-_]?number", "salary", "payroll", "credit[-_]?score"),
        "password": words("password", "passwd"),
    },
    "special_category": {
        "health": words("diagnos[ei]s", "medical[-_]?(?:record|history|condition)s?", "prescription", "blood[-_]?(?:group|type)", "patient", "disabilit(?:y|ies)", "allerg(?:y|ies)", "mental[-_]?health"),
        "ethnicity_religion_politics": words("ethnicity", "ethnic[-_]?group", "religion", "caste", "political[-_]?(?:view|opinion|party|affiliation)s?"),
        "biometric_genetic": words("biometric", "fingerprint(?!js)", "face[-_]?(?:id|recognition|encoding|embedding)", "iris[-_]?scan", "genetic", "dna[-_]?(?:sample|profile)"),
        "sex_life_orientation": words("sexual[-_]?orientation"),
        "criminal": words("criminal[-_]?record", "conviction", "police[-_]?report"),
        "children": words("child(?:ren)?[-_]?(?:name|id|dob|age|profile)", "student[-_]?(?:id|name|dob)", "guardian", "parental[-_]?consent", "is[-_]?minor"),
    },
}

PRESENCE_RULES = {
    "privacy_notice": re.compile(r"privacy[-_ ]?(?:policy|notice|statement)", re.I),
    "consent_handling": re.compile(r"consent|opt[-_]?in(?![a-z])", re.I),
    "unsubscribe_opt_out": re.compile(r"unsubscribe|opt[-_]?out", re.I),
    "account_or_data_deletion": re.compile(r"delete[-_ ]?(?:account|my[-_ ]?data|user[-_ ]?data)|deleteAccount|eraseUser|right[-_ ]to[-_ ](?:erasure|be[-_ ]forgotten)|anonymi[sz]e", re.I),
    "data_export_access": re.compile(r"export[-_]?(?:my|user)[-_]?data|data[-_]?export|downloadMyData|subject[-_ ]access", re.I),
    "retention_or_purge": re.compile(r"retention|purge|expireAfterSeconds|data[-_]?cleanup", re.I),
    "audit_logging": re.compile(r"audit[-_ ]?(?:log|trail)", re.I),
    "incident_breach_process": re.compile(r"incident[-_ ]response|data[-_ ]breach|breach[-_ ]notification", re.I),
    "dpo_contact": re.compile(r"data[-_ ]protection[-_ ]officer|\bdpo@", re.I),
    "encryption_hashing": re.compile(r"bcrypt|argon2|scrypt|pbkdf2|aes[-_]?256|\bencrypt", re.I),
    "marketing_messaging": re.compile(r"newsletter|marketing|promotional|campaign|bulk[-_ ]?(?:sms|email)|sendBulk", re.I),
    "automated_decisions_profiling": re.compile(r"profiling|risk[-_]?score|credit[-_]?scor|auto[-_]?(?:reject|approve|ban)|recommendation[-_]?engine", re.I),
    "sri_lanka_indicators": re.compile(r"\bLKR\b|\+94\d|\.lk\b|Sri ?Lanka|Asia/Colombo|payhere|\bsi[-_]LK\b|\bta[-_]LK\b"),
}

RISK_RULES = {
    "possible_secret": re.compile(
        r"AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|sk_live_[0-9a-zA-Z]{10,}|gh[pousr]_[0-9A-Za-z]{30,}|AIza[0-9A-Za-z_\-]{35}"
        r"|(?i:(?:api[_-]?key|secret|token|passw(?:or)?d)[A-Za-z_]*[\"']?\s*[:=]\s*[\"'][^\"'$\{<\s]{8,}[\"'])"
        r"|(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:/\"'$\{]+:[^\s@\"'$\{<]+@"
    ),
    "weak_password_hash": re.compile(r"(?i)\b(?:md5|sha1)\s*\(|createHash\(\s*['\"](?:md5|sha1)['\"]|hashlib\.(?:md5|sha1)"),
    "tls_verification_disabled": re.compile(r"rejectUnauthorized\s*:\s*false|verify\s*=\s*False|InsecureSkipVerify\s*:\s*true|NODE_TLS_REJECT_UNAUTHORIZED|CURLOPT_SSL_VERIFYPEER\s*,\s*(?:false|0)"),
    "plain_http_endpoint": re.compile(r"[\"']http://(?!localhost|127\.|0\.0\.0\.0|10\.|192\.168\.|www\.w3\.org|schemas?\.|xmlns|\$|\{)[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "cors_any_origin": re.compile(r"Access-Control-Allow-Origin[\"']?\s*[,:]\s*[\"']\*|origin\s*:\s*[\"']\*[\"']|CORS_ALLOW_ALL_ORIGINS\s*=\s*True"),
    "possible_pii_in_logs": re.compile(r"(?i)(?:console\.(?:log|info|debug|error|warn)|\blogger?\.\w+|\blog\.\w+|\bprint[fl]?n?\s*\(|System\.out\.).*(?:password|passwd|\btoken\b|e[-_]?mail|\bnic\b|phone|req\.body|request\.(?:body|data|POST)|card)"),
    "preticked_checkbox": re.compile(r"<input[^>]*type=[\"']checkbox[\"'][^>]*\s(?:checked|defaultChecked)(?![A-Za-z])"),
    "public_storage": re.compile(r"public-read|allUsers|allow\s+read\s*,\s*write\s*:\s*if\s+true"),
}

# dependency/import fragment -> (service, kind)
THIRD_PARTIES = {
    "google-analytics": ("Google Analytics", "analytics"), "googletagmanager": ("Google Tag Manager", "analytics"),
    "react-ga": ("Google Analytics", "analytics"), "mixpanel": ("Mixpanel", "analytics"), "posthog": ("PostHog", "analytics"),
    "amplitude": ("Amplitude", "analytics"), "hotjar": ("Hotjar", "session recording"), "clarity.ms": ("Microsoft Clarity", "session recording"),
    "@segment/": ("Segment", "analytics"), "fbevents": ("Meta Pixel", "advertising"), "react-facebook-pixel": ("Meta Pixel", "advertising"),
    "admob": ("Google AdMob", "advertising"), "google-ads": ("Google Ads", "advertising"),
    "@sentry/": ("Sentry", "error tracking"), "sentry-sdk": ("Sentry", "error tracking"), "datadog": ("Datadog", "monitoring"),
    "newrelic": ("New Relic", "monitoring"), "logrocket": ("LogRocket", "session recording"),
    "firebase": ("Firebase", "backend/cloud"), "supabase": ("Supabase", "backend/cloud"), "aws-sdk": ("AWS", "cloud"),
    "@aws-sdk/": ("AWS", "cloud"), "boto3": ("AWS", "cloud"), "@azure/": ("Azure", "cloud"), "@google-cloud/": ("Google Cloud", "cloud"),
    "google-cloud-": ("Google Cloud", "cloud"), "mongodb": ("MongoDB (check if Atlas)", "database"), "cloudinary": ("Cloudinary", "file storage"),
    "sendgrid": ("SendGrid", "email"), "mailgun": ("Mailgun", "email"), "nodemailer": ("SMTP provider (check)", "email"),
    "mailchimp": ("Mailchimp", "email marketing"), "resend": ("Resend", "email"), "postmark": ("Postmark", "email"),
    "twilio": ("Twilio", "SMS/voice"), "notify.lk": ("Notify.lk", "SMS"), "stripe": ("Stripe", "payments"), "paypal": ("PayPal", "payments"),
    "payhere": ("PayHere", "payments"), "openai": ("OpenAI", "AI"), "anthropic": ("Anthropic", "AI"),
    "generativeai": ("Google Gemini", "AI"), "@google/genai": ("Google Gemini", "AI"), "intercom": ("Intercom", "support chat"),
    "zendesk": ("Zendesk", "support"), "auth0": ("Auth0", "identity"), "@clerk/": ("Clerk", "identity"), "pinecone": ("Pinecone", "vector store"),
}
REGION_RE = re.compile(r"\b(?:us|eu|ap|me|sa|ca|af)-(?:east|west|north|south|central|northeast|southeast|southwest)-?\d\b|\b(?:asia|europe|us)-(?:south|east|west|central|north|southeast|northeast)\d\b")


def iter_files(root, skipped):
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for name in sorted(filenames):
            path = os.path.join(dirpath, name)
            if os.path.islink(path):
                skipped["symlink"] += 1
                continue
            yield path, name


def is_text_candidate(name):
    ext = os.path.splitext(name)[1].lower()
    return ext in TEXT_EXT or name.startswith(".env") or name in MANIFESTS or name in {"Dockerfile", "Makefile"}


def scan(root, max_hits):
    results = {k: defaultdict(lambda: {"count": 0, "where": []}) for k in ("personal_data", "special_category", "presence", "risk")}
    third = {}
    regions, data_files, env_files, privacy_files = {}, [], [], []
    skipped = defaultdict(int)
    scanned, truncated = 0, False

    def hit(group, key, rel, line):
        entry = results[group][key]
        entry["count"] += 1
        spot = f"{rel}:{line}"
        if len(entry["where"]) < max_hits and spot not in entry["where"]:
            entry["where"].append(spot)

    for path, name in iter_files(root, skipped):
        rel = os.path.relpath(path, root)
        ext = os.path.splitext(name)[1].lower()
        if ext in DATA_EXT and "migration" not in rel.lower():
            data_files.append(rel)
        if name.startswith(".env") and not name.endswith((".example", ".sample", ".template")):
            env_files.append(rel)
        if re.search(r"privacy", rel, re.I):
            privacy_files.append(rel)
        if name in SKIP_FILES or not is_text_candidate(name):
            skipped["non_text_or_lockfile"] += 1
            continue
        try:
            if os.path.getsize(path) > MAX_BYTES:
                skipped["larger_than_1MB"] += 1
                continue
            with open(path, encoding="utf-8", errors="ignore") as fh:
                text = fh.read()
        except OSError:
            skipped["unreadable"] += 1
            continue
        if scanned >= MAX_FILES:
            truncated = True
            break
        scanned += 1
        is_code = ext in CODE_EXT or name.startswith(".env")
        is_manifest = name in MANIFESTS
        for number, line in enumerate(text.splitlines(), 1):
            if len(line) > 2000:  # minified bundles
                skipped["very_long_lines"] += 1
                continue
            for key, rx in PRESENCE_RULES.items():
                if rx.search(line):
                    hit("presence", key, rel, number)
            if is_code:
                for group, rules in FIELD_RULES.items():
                    for key, rx in rules.items():
                        if rx.search(line):
                            hit(group, key, rel, number)
                for key, rx in RISK_RULES.items():
                    if rx.search(line):
                        hit("risk", key, rel, number)
                region = REGION_RE.search(line)
                if region:
                    regions.setdefault(region.group(0), f"{rel}:{number}")
                lowered = line.lower()
                # Only manifests, imports, script tags and env names count as evidence of a service.
                if is_manifest or name.startswith(".env") or re.search(r"\bimport\b|require\(|^\s*from\s|<script|\bsrc=|^\s*use\s", line):
                    for fragment, (service, kind) in THIRD_PARTIES.items():
                        if fragment in lowered:
                            entry = third.setdefault(service, {"kind": kind, "where": []})
                            if len(entry["where"]) < 3:
                                entry["where"].append(f"{rel}:{number}")

    ignore_text = ""
    try:
        with open(os.path.join(root, ".gitignore"), encoding="utf-8", errors="ignore") as fh:
            ignore_text = fh.read()
    except OSError:
        pass

    return {
        "root": os.path.abspath(root),
        "coverage": {"files_scanned": scanned, "file_limit_reached": truncated, "skipped": dict(skipped),
                     "ignored_directories": sorted(SKIP_DIRS)},
        "personal_data": dict(results["personal_data"]),
        "special_category": dict(results["special_category"]),
        "risk": dict(results["risk"]),
        "presence": {key: results["presence"].get(key, {"count": 0, "where": []}) for key in PRESENCE_RULES},
        "third_party": third,
        "cloud_regions": regions,
        "privacy_related_files": privacy_files[:max_hits],
        "data_files_to_check": data_files[:max_hits],
        "env_files": env_files[:max_hits],
        "gitignore_mentions_env": ".env" in ignore_text,
    }


def render(report):
    out = ["# Privacy signal scan (leads to verify, not findings)", f"Root: {report['root']}"]
    cov = report["coverage"]
    out.append(f"Files scanned: {cov['files_scanned']}  Skipped: {cov['skipped']}  File limit reached: {cov['file_limit_reached']}")
    for title, key in (("Personal data identifiers", "personal_data"), ("Special-category / children identifiers", "special_category"),
                       ("Security and consent risks", "risk"), ("Presence of safeguards (0 = no keyword match)", "presence")):
        out.append(f"\n## {title}")
        if not report[key]:
            out.append("- none matched")
        for name, entry in sorted(report[key].items()):
            out.append(f"- {name} ({entry['count']}): {', '.join(entry['where'])}")
    out.append("\n## Third-party services seen")
    out += [f"- {s} [{e['kind']}]: {', '.join(e['where'])}" for s, e in sorted(report["third_party"].items())] or ["- none matched"]
    out.append("\n## Cloud regions")
    out += [f"- {r}: {w}" for r, w in sorted(report["cloud_regions"].items())] or ["- none matched"]
    for title, key in (("Privacy-related files", "privacy_related_files"), ("Data files to check for real personal data", "data_files_to_check"),
                       ("Env files present", "env_files")):
        out.append(f"\n## {title}")
        out += [f"- {p}" for p in report[key]] or ["- none"]
    out.append(f"\n.gitignore mentions .env: {report['gitignore_mentions_env']}")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("root")
    parser.add_argument("--max-hits", type=int, default=8, help="locations listed per rule")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not os.path.isdir(args.root):
        sys.exit(f"Not a directory: {args.root}")
    report = scan(args.root, args.max_hits)
    print(json.dumps(report, indent=2) if args.json else render(report))


if __name__ == "__main__":
    main()
