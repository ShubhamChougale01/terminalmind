from openpyxl import Workbook
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side
)
from openpyxl.utils import get_column_letter

wb = Workbook()

# ── colour palette (one per phase) ──────────────────────────────────────────
PHASE_COLORS = {
    "Phase 1 - Discovery & Planning":     "DDEEFF",
    "Phase 2 - Project Setup":            "DDFFDD",
    "Phase 3 - Development":              "FFF0CC",
    "Phase 4 - Testing":                  "FFFFCC",
    "Phase 5 - Security Hardening":       "FFE0E0",
    "Phase 6 - Observability":            "F0E0FF",
    "Phase 7 - Performance":              "D0F0F0",
    "Phase 8 - Deployment":              "E8E8E8",
    "Phase 9 - Post-Launch":             "FFE8D0",
}

HEADER_FILL  = PatternFill("solid", start_color="1F3864", end_color="1F3864")
HEADER_FONT  = Font(name="Arial", bold=True, color="FFFFFF", size=10)
DATA_FONT    = Font(name="Arial", size=9)

thin = Side(border_style="thin", color="AAAAAA")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)

WRAP = Alignment(wrap_text=True, vertical="top")
CENTER_WRAP = Alignment(wrap_text=True, vertical="top", horizontal="center")

# ── data rows ────────────────────────────────────────────────────────────────
ROWS = [
    # Phase 1
    (
        "Phase 1 - Discovery & Planning", "1.1", "Requirements Gathering",
        "Business Analyst /\nProduct Manager",
        "• Conduct stakeholder interviews\n• Document functional & non-functional requirements\n• Define SLAs (uptime %, response time, compliance)",
        "Gather business goals, user personas, pain points, performance expectations from all stakeholders. Document measurable SLA thresholds and separate MVP from full scope.",
        "TC1: Verify all stakeholder sign-offs collected\nTC2: SLA thresholds are measurable & documented\nTC3: Edge cases covered — offline user, missing data, 3rd-party downtime\nTC4: MVP scope separated from full scope\nTC5: Non-functional requirements (load, security, compliance) listed"
    ),
    (
        "Phase 1 - Discovery & Planning", "1.2", "Feasibility & Risk Analysis",
        "Solution Architect /\nTech Lead",
        "• Assess technical feasibility\n• Identify risks & single points of failure\n• Map all external dependencies (payment, auth, APIs)",
        "Evaluate if the product can be built with available team/tech. Assess 3rd-party API risks and document fallback strategies for each dependency.",
        "TC1: Every external dependency has a documented fallback\nTC2: Technical risks have mitigation plans\nTC3: All 3rd-party SLAs reviewed\nTC4: Edge — key team member unavailable scenario planned\nTC5: Feasibility sign-off obtained from CTO/Tech Lead"
    ),
    (
        "Phase 1 - Discovery & Planning", "1.3", "Architecture Design",
        "Solution Architect",
        "• Design system architecture (monolith/microservices/serverless)\n• Create data flow diagrams, sequence diagrams, ERDs\n• Define consistency model & scaling plan",
        "Choose architecture pattern, eliminate single points of failure, plan horizontal vs vertical scaling, define strong vs eventual consistency strategy. Architecture must be reviewed by senior engineers.",
        "TC1: Architecture handles 10x normal traffic\nTC2: Single points of failure eliminated or mitigated\nTC3: ERDs cover all entities and relationships\nTC4: Edge — multi-region failover documented\nTC5: Architecture reviewed & approved by senior engineers"
    ),
    # Phase 2
    (
        "Phase 2 - Project Setup", "2.1", "Repository & Tooling Setup",
        "DevOps Engineer /\nSenior Developer",
        "• Initialize git repo (.gitignore, README, CLAUDE.md)\n• Define branching strategy (main→develop→feature/*)\n• Configure linting, Prettier, pre-commit hooks (Husky)",
        "Set up version control with Conventional Commits, configure ESLint/Prettier/Black, add Husky pre-commit hooks to enforce quality gates before every commit.",
        "TC1: Commit with lint errors blocked by pre-commit hook\nTC2: Force push to main is blocked\nTC3: .gitignore excludes .env and secrets\nTC4: Edge — hook bypass (--no-verify) flagged in CI\nTC5: README documents setup steps for new developers"
    ),
    (
        "Phase 2 - Project Setup", "2.2", "Environment Strategy",
        "DevOps Engineer /\nCloud Architect",
        "• Configure local/dev/staging/prod environments\n• Set up secret management (Vault/AWS Secrets Manager)\n• Implement feature flags for controlled rollouts",
        "Create per-environment .env files with no committed secrets. Integrate secret manager. Configure feature flags so new features can be deployed without releasing to all users.",
        "TC1: No secrets exist in git history\nTC2: Environment variables differ between staging and prod\nTC3: Feature flag toggles work without redeployment\nTC4: Edge — secret manager unreachable at startup handled gracefully\nTC5: Prod environment not accessible from dev pipelines"
    ),
    (
        "Phase 2 - Project Setup", "2.3", "CI/CD Pipeline Setup",
        "DevOps Engineer",
        "• Build pipeline: lint → test → build → security scan → deploy\n• Block merges on test failure\n• Manual approval gate for prod deploys",
        "Configure GitHub Actions/GitLab CI/Jenkins. Pipeline runs on every PR, blocks merges on failures, runs security scans, auto-deploys to dev on merge to develop, requires manual approval for prod.",
        "TC1: Pipeline fails and blocks PR when unit test fails\nTC2: Security scan blocks deploy on critical vulnerability\nTC3: Pipeline runs under 10 minutes for fast feedback\nTC4: Edge — pipeline fails mid-deploy, rollback triggered automatically\nTC5: Prod deploy requires manual approval gate"
    ),
    # Phase 3
    (
        "Phase 3 - Development", "3.1", "Core Feature Development",
        "Software Developer /\nFull Stack Engineer",
        "• Build features against interfaces\n• Implement input validation at all system boundaries\n• Sanitize all user input (prevent XSS, SQLi, command injection)",
        "Develop features following SOLID principles. Validate and sanitize all inputs at API, form, and file upload boundaries. Never trust client-side data on the server.",
        "TC1: Null/empty input returns 400 with meaningful message, not 500\nTC2: SQL injection attempt blocked and logged\nTC3: XSS payload in form input sanitized before storage\nTC4: Edge — Unicode, emojis, RTL text in all input fields\nTC5: Max-length strings don't cause database overflow"
    ),
    (
        "Phase 3 - Development", "3.2", "Edge Case Handling",
        "Software Developer /\nQA Engineer",
        "• Implement optimistic locking for concurrent writes\n• Add idempotency keys for mutations\n• Set request size limits, timeouts on all external calls\n• File type validation by magic bytes + virus scan",
        "Handle concurrent writes with locking, use UTC everywhere for timestamps, normalize to UTF-8, validate file types by magic bytes (not extension), virus scan all uploads, set timeouts on every external call.",
        "TC1: Two users buying last item simultaneously — only one succeeds\nTC2: File with .jpg extension but PDF magic bytes — rejected\nTC3: 100MB payload returns 413 error\nTC4: External API timeout — fails gracefully with retry\nTC5: Leap year Feb 29 stored and retrieved correctly\nTC6: DST transition timestamp stored and returned in correct UTC"
    ),
    (
        "Phase 3 - Development", "3.3", "API Design",
        "Backend Developer /\nAPI Designer",
        "• Version all endpoints (/api/v1/)\n• Consistent error response schema\n• Pagination on all list endpoints\n• Rate limiting per user/IP\n• Idempotency keys on payment/mutation endpoints",
        "All endpoints versioned, uniform error format, list endpoints paginated with cursor, per-user and per-IP rate limiting, idempotency keys on payments. Deprecation headers on old versions.",
        "TC1: List endpoint without pagination returns first page with next cursor\nTC2: Rate limit — 101st request in window returns 429\nTC3: Duplicate payment with same idempotency key — no double charge\nTC4: Deprecated v1 endpoint returns deprecation header pointing to v2\nTC5: Edge — negative page size handled gracefully"
    ),
    (
        "Phase 3 - Development", "3.4", "Database Design & Setup",
        "Database Administrator /\nBackend Developer",
        "• Write versioned, reversible migrations\n• Add indexes on FK and query filter columns\n• Configure connection pooling\n• Implement soft deletes where audit trail needed",
        "All migrations versioned and reversible. Passwords hashed with bcrypt/argon2. Soft deletes use deleted_at column. Connection pool sized per environment. No plaintext sensitive data stored.",
        "TC1: Migration rollback restores DB to previous state without data loss\nTC2: Query on indexed column runs under 100ms with 1M rows\nTC3: Plaintext password search returns no results in DB\nTC4: Soft-deleted record not returned in standard queries, accessible in admin\nTC5: Exceeding connection pool queues requests, does not crash service"
    ),
    # Phase 4
    (
        "Phase 4 - Testing", "4.1", "Unit Testing",
        "Software Developer /\nQA Engineer",
        "• Test all pure functions, validators, and business logic\n• Cover happy path, null inputs, boundary values, error conditions\n• Minimum 80% code coverage\n• Fast, isolated — no DB or network calls",
        "Write isolated unit tests covering all business logic with edge cases. Tests must be fast and not depend on external systems. Coverage gate enforced in CI pipeline.",
        "TC1: Validator rejects empty string input\nTC2: Validator rejects string exceeding max length\nTC3: Business logic handles division-by-zero gracefully\nTC4: Date parser handles Feb 29 on non-leap year correctly\nTC5: Currency calculation avoids floating-point precision errors"
    ),
    (
        "Phase 4 - Testing", "4.2", "Integration Testing",
        "QA Engineer /\nBackend Developer",
        "• Test API endpoints with real database\n• Validate auth flows and authorization\n• Test queue publish/consume cycles",
        "Spin up real DB, test full request-response cycle including auth, authorization, DB writes and reads, queue publishing and consuming. Run against staging-like environment.",
        "TC1: Authenticated request returns 200, unauthenticated returns 401\nTC2: User A cannot access User B's data — returns 403\nTC3: Message published to queue is consumed within SLA\nTC4: DB transaction rollback on partial failure leaves no orphaned records\nTC5: Expired JWT returns 401 with refresh token hint"
    ),
    (
        "Phase 4 - Testing", "4.3", "End-to-End Testing",
        "QA Engineer /\nSDET",
        "• Automate critical user journeys (signup→purchase→receipt)\n• Use Playwright/Cypress against staging environment\n• Run on every PR and nightly",
        "Cover signup, login, core feature use, payment, logout. Test on mobile and desktop viewports. Run in CI on every PR and full suite nightly.",
        "TC1: New user can register, verify email, and log in\nTC2: User completes purchase and receives email receipt\nTC3: Expired session redirected to login, then back to original page\nTC4: Edge — user loses internet mid-checkout, resumes and completes\nTC5: Mobile (375px viewport) — all flows work"
    ),
    (
        "Phase 4 - Testing", "4.4", "Load & Stress Testing",
        "Performance Engineer /\nDevOps Engineer",
        "• Run load tests at 1x, 10x, and spike traffic\n• Measure p50/p95/p99 latency\n• Identify and fix bottlenecks before launch",
        "Use k6/Locust/Artillery to simulate normal load, peak load (e.g. Black Friday), and sudden traffic spikes. Verify auto-scaling triggers. Find the breaking point before users do.",
        "TC1: At 1x load — p99 latency under SLA threshold\nTC2: At 10x load — service degrades gracefully, no data loss\nTC3: Spike 0→100x in 10 seconds — auto-scaling triggers within 60s\nTC4: DB connection pool exhaustion — requests queue, not crash\nTC5: Load test run after each major release to catch regressions"
    ),
    # Phase 5
    (
        "Phase 5 - Security Hardening", "5.1", "Application Security (OWASP Top 10)",
        "Security Engineer /\nBackend Developer",
        "• Parameterized queries for all DB access\n• MFA support, secure session management\n• RBAC on every endpoint\n• HTTPS + HSTS, CSRF tokens, CSP headers\n• Dependency scanning (Snyk/Dependabot)",
        "Prevent SQLi with parameterized queries, enforce HTTPS with HSTS, add CSRF tokens, configure Content Security Policy headers, run dependency vulnerability scanning weekly.",
        "TC1: SQL injection payload in search field returns 400, not data\nTC2: CSRF token missing on POST request returns 403\nTC3: HTTP request redirected to HTTPS automatically\nTC4: Dependency with critical CVE — pipeline blocks deploy\nTC5: User without admin role cannot access admin endpoint — 403"
    ),
    (
        "Phase 5 - Security Hardening", "5.2", "Infrastructure Security",
        "Cloud Architect /\nDevOps Engineer",
        "• Least-privilege IAM roles for all services\n• DB in private subnet — no public exposure\n• Security groups deny by default\n• Container image scanning before every deploy",
        "DB in private subnet with no public IP. IAM roles have minimum permissions. All inbound traffic denied by default. Container images scanned with Trivy/Snyk before deploy. No secrets in container layers.",
        "TC1: DB port 5432 not reachable from public internet\nTC2: IAM role for app cannot access S3 buckets outside its scope\nTC3: Container with critical CVE blocked from deploying to prod\nTC4: Security group opening port 22 publicly triggers alert\nTC5: No hardcoded credentials in container image layers"
    ),
    (
        "Phase 5 - Security Hardening", "5.3", "Security Testing (SAST/DAST/Pentest)",
        "Security Engineer /\nExternal Pen Tester",
        "• SAST integrated in CI pipeline (CodeQL/SonarQube)\n• DAST run weekly against staging (OWASP ZAP)\n• External penetration test before first launch\n• All critical & high findings fixed before go-live",
        "Integrate static analysis in CI for every PR. Run dynamic analysis weekly on staging. Engage external pen testers before public launch. Zero critical findings required before prod release.",
        "TC1: SAST finds hardcoded secret — blocks PR\nTC2: DAST discovers open redirect — fixed before launch\nTC3: Pen test report: zero critical findings before prod launch\nTC4: XSS payload in URL parameter blocked by WAF\nTC5: All pen test findings re-tested after fixes to confirm remediation"
    ),
    # Phase 6
    (
        "Phase 6 - Observability", "6.1", "Structured Logging Setup",
        "Backend Developer /\nDevOps Engineer",
        "• Implement structured JSON logging on all requests\n• Include: timestamp (UTC), request_id, user_id, endpoint, status, duration\n• Ship logs to ELK/Datadog/CloudWatch\n• No PII in logs",
        "Every request produces a structured log entry. Errors include stack traces and user context. Logs are searchable, retained per compliance policy, and contain no passwords or card numbers.",
        "TC1: Every API request produces a log entry with request_id\nTC2: Error log includes stack trace and user context\nTC3: Log search by user_id returns all their activity\nTC4: No PII (passwords, credit cards) appears in logs\nTC5: Log volume spike triggers alert (possible attack or bug)"
    ),
    (
        "Phase 6 - Observability", "6.2", "Metrics & Alerting",
        "DevOps Engineer /\nSRE",
        "• Set up Prometheus+Grafana or Datadog dashboards\n• Track p50/p95/p99 latency, error rate, throughput\n• Configure PagerDuty alerts on symptoms (not causes)\n• Tune thresholds to prevent alert fatigue",
        "Track latency percentiles, error rate, throughput, DB connection pool, queue depth. Alert when error rate > 1% or p99 exceeds SLA. Route to PagerDuty for on-call. Link runbooks in every alert.",
        "TC1: Error rate exceeds 1% — PagerDuty alert fires within 2 minutes\nTC2: p99 latency exceeds SLA — alert fires with runbook link\nTC3: False positive alert rate below 5%\nTC4: Dashboard shows real-time traffic breakdown by endpoint\nTC5: On-call engineer can diagnose incident using dashboard alone"
    ),
    (
        "Phase 6 - Observability", "6.3", "Distributed Tracing & Health Checks",
        "Backend Developer /\nSRE",
        "• Implement /health (liveness) and /ready (readiness) endpoints\n• Integrate Jaeger/Zipkin/Datadog APM\n• Traces span all services with latency breakdown",
        "/health checks if app is running (returns 200 even if DB is down). /ready checks if app can take traffic (returns 503 if DB unavailable). Traces correlate logs across all services via trace ID.",
        "TC1: /health returns 200 when app is running, even if DB is down\nTC2: /ready returns 503 when DB connection is unavailable\nTC3: Trace for slow request shows which service/query is the bottleneck\nTC4: Load balancer removes unhealthy instance based on /ready\nTC5: Trace ID correlates log entries across 3 microservices for one request"
    ),
    # Phase 7
    (
        "Phase 7 - Performance", "7.1", "Backend Performance Optimization",
        "Backend Developer /\nDBA",
        "• Run EXPLAIN ANALYZE on queries over 100ms\n• Implement L1 (in-memory), L2 (Redis), L3 (CDN) caching\n• Move heavy jobs to async queues (SQS/RabbitMQ/Kafka)\n• Configure DB and HTTP connection pooling",
        "Optimize slow queries with indexes. Add Redis caching for frequent reads with appropriate invalidation strategy. Push heavy operations to async queues so APIs return immediately.",
        "TC1: Slow query after index addition runs under 50ms with 1M rows\nTC2: Cache hit returns response in under 5ms\nTC3: Cache miss falls through to DB correctly\nTC4: Heavy email job moved to queue — API returns 202 immediately\nTC5: Cache invalidation on data update — stale data not served"
    ),
    (
        "Phase 7 - Performance", "7.2", "Frontend Performance Optimization",
        "Frontend Developer",
        "• Analyze bundle size (webpack-bundle-analyzer)\n• Lazy load all routes and heavy components\n• Convert images to WebP, serve at correct sizes\n• Serve static assets via CDN\n• Target LCP < 2.5s, FID < 100ms, CLS < 0.1",
        "Reduce initial JS bundle below 200KB gzipped. Lazy load routes. Optimize images with WebP and lazy loading. Achieve Core Web Vitals targets. Serve all static assets through CDN.",
        "TC1: Lighthouse score above 90 on mobile\nTC2: LCP under 2.5s on 3G throttled connection\nTC3: No layout shift (CLS < 0.1) on page load\nTC4: Initial JS bundle under 200KB gzipped\nTC5: Image served within 20% of display size (no over-fetching)"
    ),
    # Phase 8
    (
        "Phase 8 - Deployment", "8.1", "Deployment Strategy Configuration",
        "DevOps Engineer /\nSRE",
        "• Configure blue/green or canary deployment\n• Set automated rollback on error rate spike\n• Retain last 3 deployment artifacts for emergency rollback",
        "Blue/green for zero-downtime deploys with instant rollback. Canary starts at 1% traffic, ramps to 10% then 100%. Automated rollback triggers if error rate spikes above threshold during canary.",
        "TC1: Blue/green swap completes with zero dropped requests\nTC2: Canary deploy rolled back automatically when error rate hits 5%\nTC3: Rollback completes within 2 minutes of trigger\nTC4: Last 3 deployment artifacts retained for emergency rollback\nTC5: Zero-downtime verified with continuous ping during deploy"
    ),
    (
        "Phase 8 - Deployment", "8.2", "Database Migration in Production",
        "DBA /\nBackend Developer",
        "• Use expand-contract pattern for all schema changes\n• Never drop columns in same deploy as code change\n• Run migration before new code goes live\n• Test rollback script in staging before prod",
        "Add new column before removing old one. Run migrations before deploying new code. Rollback scripts tested in staging. Migrations on large tables must use non-locking techniques.",
        "TC1: New column added with default value — old code still works\nTC2: Migration rollback script restores schema without data loss\nTC3: Migration on 10M-row table completes without table lock\nTC4: Both old and new code versions work during migration window\nTC5: Migration failure triggers alert and stops deploy pipeline"
    ),
    (
        "Phase 8 - Deployment", "8.3", "Production Readiness Sign-off",
        "Tech Lead /\nEngineering Manager /\nSRE",
        "• Complete production readiness checklist\n• Verify auto-scaling, multi-AZ, backup/restore\n• Confirm on-call rotation, runbooks, DR plan\n• Obtain named sign-offs on all critical items",
        "Verify auto-scaling tested, multi-AZ configured, backup restore tested (not just backup), DR drilled, all secrets in secret manager, on-call rotation defined, runbooks written for top 5 failure scenarios.",
        "TC1: DR drill completed — RTO and RPO targets met\nTC2: Backup restore tested with real data in staging\nTC3: On-call engineer resolves simulated incident using runbook\nTC4: Auto-scaling adds capacity within 60s of load spike\nTC5: All critical checklist items signed off by named owners"
    ),
    # Phase 9
    (
        "Phase 9 - Post-Launch", "9.1", "Day 1 / Week 1 Monitoring",
        "SRE /\nDevOps Engineer /\nOn-Call Engineer",
        "• Monitor error rates and latency vs baseline\n• Watch DB connections, memory, CPU\n• Hotfix process ready to deploy within 1 hour\n• War room channel active for first 48 hours",
        "Compare all key metrics to pre-launch baseline. Triage any deviation immediately. Have full team on standby. Hotfix must be deployable within 1 hour of merge. Triage user-reported bugs within 2 hours.",
        "TC1: Error rate remains below 0.5% in first 24 hours\nTC2: Hotfix deployed to prod in under 1 hour from merge\nTC3: DB connection pool utilization stays below 80%\nTC4: No memory leak detected (memory stable over 24 hours)\nTC5: All user-reported bugs triaged within 2 hours of report"
    ),
    (
        "Phase 9 - Post-Launch", "9.2", "Ongoing Operations & Feedback Loop",
        "Product Manager /\nEngineering Manager /\nSRE",
        "• Weekly automated dependency updates (Dependabot/Renovate)\n• Monthly chaos engineering in staging\n• Blameless post-mortems within 48h of every incident\n• Monthly SLO compliance reports",
        "Automated dependency PRs weekly. Monthly chaos tests in staging. SLO reports monthly. Blameless post-mortems within 48 hours of every incident. User analytics and error tracking feed back into product backlog.",
        "TC1: Monthly SLO report shows uptime above agreed threshold\nTC2: Post-mortem published within 48 hours of P1 incident\nTC3: Chaos test — killing one service instance causes no user-visible downtime\nTC4: Dependency with critical CVE patched and deployed within 24 hours\nTC5: Top 3 user-reported issues reflected in next sprint backlog"
    ),
]

# ── SHEET 1: Production Readiness ────────────────────────────────────────────
ws = wb.active
ws.title = "Production Readiness"

HEADERS = [
    "Phase", "Step", "Step Name", "Designation",
    "Work To Be Completed", "Description of Work", "Test Cases / Scenarios"
]
COL_WIDTHS = [32, 7, 28, 30, 48, 62, 72]

# header row
for col_idx, (h, w) in enumerate(zip(HEADERS, COL_WIDTHS), start=1):
    cell = ws.cell(row=1, column=col_idx, value=h)
    cell.font      = HEADER_FONT
    cell.fill      = HEADER_FILL
    cell.alignment = CENTER_WRAP
    cell.border    = BORDER
    ws.column_dimensions[get_column_letter(col_idx)].width = w

ws.row_dimensions[1].height = 28
ws.freeze_panes = "A2"

# data rows
for row_idx, row_data in enumerate(ROWS, start=2):
    phase = row_data[0]
    fill_color = PHASE_COLORS.get(phase, "FFFFFF")
    fill = PatternFill("solid", start_color=fill_color, end_color=fill_color)

    for col_idx, value in enumerate(row_data, start=1):
        cell = ws.cell(row=row_idx, column=col_idx, value=value)
        cell.font      = DATA_FONT
        cell.fill      = fill
        cell.border    = BORDER
        cell.alignment = CENTER_WRAP if col_idx <= 3 else WRAP

    ws.row_dimensions[row_idx].height = 130

# ── SHEET 2: Summary ─────────────────────────────────────────────────────────
ws2 = wb.create_sheet("Summary")

S_HEADERS = ["Phase", "Owner Role(s)", "Key Deliverable", "Exit Criteria"]
S_WIDTHS   = [35, 42, 50, 60]

for col_idx, (h, w) in enumerate(zip(S_HEADERS, S_WIDTHS), start=1):
    cell = ws2.cell(row=1, column=col_idx, value=h)
    cell.font      = HEADER_FONT
    cell.fill      = HEADER_FILL
    cell.alignment = CENTER_WRAP
    cell.border    = BORDER
    ws2.column_dimensions[get_column_letter(col_idx)].width = w

ws2.row_dimensions[1].height = 28
ws2.freeze_panes = "A2"

SUMMARY_ROWS = [
    (
        "Phase 1 - Discovery & Planning",
        "Business Analyst, Product Manager,\nSolution Architect, Tech Lead",
        "Signed-off requirements doc, feasibility report, architecture diagram",
        "All stakeholders signed off; SLAs defined; architecture approved by senior engineers"
    ),
    (
        "Phase 2 - Project Setup",
        "DevOps Engineer,\nSenior Developer, Cloud Architect",
        "Git repo, CI/CD pipeline, environment configs, secret management",
        "Pipeline blocks bad commits; secrets not in repo; all environments provisioned"
    ),
    (
        "Phase 3 - Development",
        "Software Developer, Backend Developer,\nFull Stack Engineer, DBA",
        "Feature code, APIs, database schema, edge case handling",
        "All input validated; no plaintext secrets in DB; APIs versioned and rate-limited"
    ),
    (
        "Phase 4 - Testing",
        "QA Engineer, SDET,\nPerformance Engineer, Developer",
        "Unit/integration/E2E/load test suites",
        "≥80% unit coverage; E2E on critical flows passes; system holds 10x normal load"
    ),
    (
        "Phase 5 - Security Hardening",
        "Security Engineer, Cloud Architect,\nExternal Pen Tester",
        "SAST/DAST integrated; pen test completed; infra hardened",
        "Zero critical pen test findings; SAST in CI; DB not publicly accessible"
    ),
    (
        "Phase 6 - Observability",
        "Backend Developer, DevOps Engineer, SRE",
        "Structured logging, metrics dashboards, distributed tracing, health checks",
        "Every request logged; alerts fire within 2 min of SLA breach; /health & /ready live"
    ),
    (
        "Phase 7 - Performance",
        "Backend Developer, DBA,\nFrontend Developer",
        "Optimized queries, caching layer, async job queues, CDN",
        "p99 latency meets SLA; Lighthouse > 90 mobile; LCP < 2.5s"
    ),
    (
        "Phase 8 - Deployment",
        "DevOps Engineer, SRE,\nDBA, Tech Lead, Engineering Manager",
        "Canary/blue-green deploy; migration scripts; prod readiness sign-off",
        "Zero-downtime deploy verified; rollback under 2 min; all checklist items signed off"
    ),
    (
        "Phase 9 - Post-Launch",
        "SRE, DevOps Engineer,\nProduct Manager, Engineering Manager",
        "Monitoring baseline, hotfix process, post-mortems, SLO reporting",
        "Error rate < 0.5% in week 1; post-mortems within 48h; monthly SLO reports published"
    ),
]

for row_idx, row_data in enumerate(SUMMARY_ROWS, start=2):
    phase = row_data[0]
    fill_color = PHASE_COLORS.get(phase, "FFFFFF")
    fill = PatternFill("solid", start_color=fill_color, end_color=fill_color)
    for col_idx, value in enumerate(row_data, start=1):
        cell = ws2.cell(row=row_idx, column=col_idx, value=value)
        cell.font      = DATA_FONT
        cell.fill      = fill
        cell.border    = BORDER
        cell.alignment = CENTER_WRAP if col_idx == 1 else WRAP
    ws2.row_dimensions[row_idx].height = 70

out_path = r"C:\Users\shubham.chougale_cod\Downloads\Myproj\claude\cli_project\Production_Readiness_Chart.xlsx"
wb.save(out_path)
print(f"Saved: {out_path}")
