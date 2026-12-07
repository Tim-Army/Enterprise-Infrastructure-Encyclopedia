# Chapter 04: Associate Google Workspace Administrator and Data Practitioner

## Learning Objectives

- Identify the two associate certifications beyond Cloud Engineer and the
  distinct roles they serve
- Explain that Google Workspace Administrator sits at **associate** level,
  and why older references may place it differently
- Describe the Workspace administrator's domain — the collaboration
  platform, not the cloud platform
- Describe what Data Practitioner validates and where it sits relative to
  the professional data certifications
- Choose among the three associate certifications by the work you actually
  do

## Theory and Architecture

### Three associate certifications, three different products

Google's associate level holds three certifications, and a reader who
assumes they are three flavors of the same thing will choose badly:

| Certification | Product surface |
| --- | --- |
| Cloud Engineer | Google Cloud Platform — compute, network, storage, IAM ([Chapter 03](03-associate-cloud-engineer.md)) |
| Google Workspace Administrator | Google Workspace — the collaboration suite |
| Data Practitioner | Google Cloud's data services, at a practitioner level |

All three are **2 hours, $125, 50–60 multiple choice and multiple select
questions**, valid **three years**, with no prerequisites (verified
23 July 2026).

### Google Workspace Administrator: a different platform

This certification covers **Google Workspace** — Gmail, Drive, Calendar,
Meet, and the admin console that governs them — rather than Google Cloud
Platform. The subject is the collaboration environment: user and group
provisioning, organizational units, service configuration, mail routing
and compliance, endpoint and data-security controls, and the admin
console's audit and reporting surface.

Two things worth flagging:

- **It sits at associate level.** Google's certification page lists it
  under Associate certifications. Older references may present Workspace
  administration differently, and because Google Cloud certifications have
  **no exam codes** ([Chapter 01](01-the-google-cloud-certification-program-levels-and-validity.md)),
  a re-leveling leaves no version number behind to signal the change.
  Confirm the level on the page rather than from recollection.
- **It is largely orthogonal to the rest of this volume.** A Google Cloud
  infrastructure engineer gains little from it, and a Workspace
  administrator gains little from Associate Cloud Engineer. They are
  different jobs that happen to share a vendor.

### Data Practitioner: the data on-ramp

**Data Practitioner** validates working ability with Google Cloud's data
services at a practitioner rather than architect level — preparing,
storing, and analyzing data using the platform's managed services, and
understanding the shape of the data lifecycle on Google Cloud.

It is the on-ramp to the professional data certifications in
[Chapter 08](08-data-and-ml-professionals-data-engineer-database-engineer-and-machine-learning-engineer.md):
Data Engineer, Cloud Database Engineer, and Machine Learning Engineer. Its
place in the program mirrors DP-900's on Azure — the cheap way to test
whether the data domain suits you before committing to a professional
credential — except that it sits at associate rather than foundational
level, so it assumes real hands-on work rather than vocabulary alone.

Note the Next '26 refresh named **Google Cloud's data and analytics stack**
specifically ([Chapter 01](01-the-google-cloud-certification-program-levels-and-validity.md)).
Of everything in this volume, Data Practitioner and the professional data
certifications are the most likely to have moved recently — read the exam
guide.

### Choosing among the three

- Running infrastructure on Google Cloud → **Cloud Engineer**.
- Administering the collaboration suite → **Google Workspace
  Administrator**.
- Working with data on Google Cloud, without yet being an architect →
  **Data Practitioner**.

Holding two of these is unusual and generally reflects a genuinely split
role rather than a stronger portfolio.

## Design Considerations

- **Confirm the level before planning.** With no exam codes, Workspace
  Administrator's associate placement is exactly the kind of fact that
  goes stale silently in third-party material.
- **Do not treat Workspace as a Google Cloud stepping stone.** It is a
  different product with a different admin surface; it does not prepare
  you for Cloud Engineer, and Cloud Engineer does not prepare you for it.
- **Use Data Practitioner as a decision point.** If the professional data
  track appeals but the commitment feels large, this is the cheaper test —
  and unlike a foundational credential it certifies actual practice.
- **Read the data exam guides carefully right now.** The Next '26 refresh
  names the data and analytics stack; material predating it may omit
  examined products.
- **Three-year validity applies to all three.** These are cheaper to hold
  than any professional certification (Chapter 05 onward), which run two
  years.

## Implementation and Automation

### Confirming a certification's level from the source

```bash
# With no exam codes, the level on Google's own page is the fact to check.
curl -sL -A "Mozilla/5.0" https://cloud.google.com/learn/certification \
  | sed 's/<[^>]*>/\n/g' | grep -n -A 12 '^Associate certification$' | head -20
```

### Data Practitioner: reading a dataset's shape

```bash
# BigQuery is the center of Google Cloud's analytics stack
bq ls --project_id=<PROJECT_ID>
```

```bash
# Inspect a table's schema and row count before querying it
bq show --schema --format=prettyjson <PROJECT_ID>:<DATASET>.<TABLE>
```

```bash
# A dry run reports bytes scanned without incurring query cost —
# the single most useful habit in BigQuery work
bq query --use_legacy_sql=false --dry_run \
  'SELECT COUNT(*) FROM `<PROJECT_ID>.<DATASET>.<TABLE>`'
```

### Workspace: the admin surface is not gcloud

```text
# Google Workspace administration happens in the Admin console
# (admin.google.com) and the Admin SDK, not in gcloud. That separation
# is itself the point: a Google Cloud engineer's tooling does not carry
# over. The Admin SDK Directory API is the programmatic surface:
#
#   https://developers.google.com/admin-sdk/directory
```

## Validation and Troubleshooting

- **Level check first.** Before building a study plan around Workspace
  Administrator, confirm on Google's certification page that it still sits
  at associate level and still exists under that name.
- **Always dry-run a BigQuery query.** `--dry_run` reports bytes scanned
  before you pay for them. A query that scans a partitioned table without
  a partition filter is the classic surprise cost, and the dry run exposes
  it.
- **Distinguish dataset location errors from permission errors.** BigQuery
  datasets are regional; querying across incompatible locations fails in a
  way that looks like a permissions problem but is not.
- **Do not test Workspace changes on a live tenant.** Unlike a Google Cloud
  project, a Workspace tenant usually holds real users and real mail. Use a
  trial tenant or a dedicated organizational unit.

## Security and Best Practices

- Workspace administration touches real user mail and files. Scope admin
  roles narrowly, prefer delegated admin roles over super-admin, and
  enable two-step verification on any account holding them.
- Data work touches real data. Apply least privilege on BigQuery datasets
  and Cloud Storage buckets, and prefer authorized views over granting
  table-level access when sharing analysis.
- BigQuery costs scale with bytes scanned, not rows returned. Dry-run
  first, filter on partition columns, and avoid `SELECT *` on wide tables —
  this is both an examinable practice and the main way study labs become
  expensive.
- Keep the sandbox project and budget alert from Chapter 01 active for all
  data labs.

## References and Knowledge Checks

**References**

- [Associate Google Workspace Administrator](https://cloud.google.com/certification/associate-google-workspace-administrator)
- [Associate Data Practitioner](https://cloud.google.com/learn/certification/data-practitioner)
- [Google Cloud certification](https://cloud.google.com/learn/certification) —
  the level groupings, and the Next '26 refresh notice.
- [Appendix — Google Cloud Certifications and Course Access](../../volume-997-master-appendices/chapters/10-appendix-google-cloud-certifications-and-course-access.md)
- See [Chapter 08](08-data-and-ml-professionals-data-engineer-database-engineer-and-machine-learning-engineer.md)
  for the professional data certifications Data Practitioner leads to.

**Knowledge checks** *(original conceptual review questions — not
reproductions of any Google exam item)*

1. Name the three associate certifications and the product surface each
   covers.
2. Why is Workspace Administrator's level worth confirming, and what makes
   that harder in Google's program than in Azure's?
3. Where does Data Practitioner sit relative to the professional data
   certifications, and how does it compare to Azure's DP-900?
4. Why does a BigQuery dry run matter before running a query?
5. Why is a Workspace tenant a worse place to experiment than a Google
   Cloud project?

## Hands-On Lab

These labs cover the exam-guide topics for both associate certifications
in this chapter. **Data Practitioner** is exercised through the Google
Cloud data surface (BigQuery, Cloud Storage) topic by topic. **Google
Workspace Administrator** is administered in the Admin console and Admin
SDK, **not** `gcloud` — so its labs are console-and-API walkthroughs with
the exact navigation and the observable result, since a Google Cloud
project cannot stand in for a Workspace tenant. Mapping is in the
[volume README](../README.md#lab-coverage-associate-workspace-administrator-and-data-practitioner).

**Cost note:** BigQuery dry runs and public-dataset reads are free.
Workspace labs need a Workspace tenant (a trial tenant, never production).
Lab 4.16 cleans up the Google Cloud project.

**Prerequisites**

```bash
export PROJECT_ID="$(gcloud config get-value project)"
bq mk --dataset --location=us-central1 "${PROJECT_ID}:dp_lab" 2>/dev/null; echo ok
```

**Expected result:** `ok`, and `dp_lab` visible in `bq ls`.

### Lab 4.1 — Prepare and process data *(Data Practitioner 1.1)*

```bash
bq query --use_legacy_sql=false --dry_run \
 'SELECT word, LOWER(word) AS norm, LENGTH(word) AS len
  FROM `bigquery-public-data.samples.shakespeare` WHERE word_count > 100'
```

**Expected result:** a bytes estimate, no execution. Preparation is
transformation expressed as SQL — normalizing and deriving columns before
they land.

**Rollback:** None — read-only; this lab only inspects state or dry-runs commands (no resources are created), so there is nothing to revert.

### Lab 4.2 — Extract and load into storage systems *(Data Practitioner 1.2)*

```bash
bq query --use_legacy_sql=false --destination_table="${PROJECT_ID}:dp_lab.top_words" \
 --replace 'SELECT word, word_count FROM `bigquery-public-data.samples.shakespeare`
  WHERE corpus = "hamlet" ORDER BY word_count DESC LIMIT 50'
bq query --use_legacy_sql=false 'SELECT COUNT(*) FROM `'"${PROJECT_ID}"'.dp_lab.top_words`'
```

**Expected result:** `50`. ELT loads into BigQuery as the target system —
the row count confirms the load, not the job's success flag.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.3 — Data analysis and presentation *(Data Practitioner 2.x)*

```bash
bq query --use_legacy_sql=false --format=csv \
 'SELECT word, word_count FROM `'"${PROJECT_ID}"'.dp_lab.top_words` ORDER BY word_count DESC LIMIT 5'
```

**Expected result:** CSV with a header and five rows — the shape a
presentation layer consumes. For the ML sub-topic (2.3), a `CREATE MODEL`
in BigQuery ML is the low-code path; confirm the current guide's product
list before studying it, since this area moves.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.4 — Design and implement simple pipelines *(Data Practitioner 3.1)*

```bash
bq query --use_legacy_sql=false \
 'CREATE OR REPLACE VIEW `'"${PROJECT_ID}"'.dp_lab.v_top` AS
  SELECT word, word_count FROM `'"${PROJECT_ID}"'.dp_lab.top_words` WHERE word_count > 20'
bq show --format=prettyjson "${PROJECT_ID}:dp_lab.v_top" | grep '"query"' | head -1
```

**Expected result:** the view definition echoed back — the simplest
durable pipeline step, a transformation consumers depend on.

**Rollback:** delete the resources this lab creates (`az … delete` / `gcloud … delete`), or run this chapter's Cleanup lab, which deletes the resource group / project and every resource created in the chapter.

### Lab 4.5 — Schedule, automate, and monitor *(Data Practitioner 3.2)*

```bash
bq ls -j --max_results=3 --format='table(jobId, state, statistics.query.totalBytesProcessed)'
```

**Expected result:** recent jobs with `state: DONE` and bytes processed —
the monitoring surface for automated data tasks.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.6 — Configure access control and governance *(Data Practitioner 4.1)*

```bash
bq show --format=prettyjson "${PROJECT_ID}:dp_lab" | grep -A6 '"access"' | head -10
```

**Expected result:** the dataset access list. Governance here is
dataset-level IAM plus authorized views — sharing the view, not the base
table.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.7 — Configure lifecycle management *(Data Practitioner 4.2)*

```bash
bq update --default_table_expiration 3600 "${PROJECT_ID}:dp_lab"
bq show --format=prettyjson "${PROJECT_ID}:dp_lab" | grep defaultTableExpiration
```

**Expected result:** `defaultTableExpiration` set to `3600000` ms. A
default expiration is lifecycle management as a data-governance control —
tables age out automatically.

**Rollback:** delete the resources this lab creates (`az … delete` / `gcloud … delete`), or run this chapter's Cleanup lab, which deletes the resource group / project and every resource created in the chapter.

### Lab 4.8 — Workspace: managing the user life cycle *(Workspace 1.1)*

```text
Admin console → Directory → Users → Add new user.
Or the Admin SDK Directory API:
  POST https://admin.googleapis.com/admin/directory/v1/users
    { "primaryEmail": "test.user@your-domain",
      "name": {"givenName":"Test","familyName":"User"},
      "password": "<generated>" }
```

**Expected result:** the user appears in Directory → Users with status
**Active**, and a `200` with the user resource from the API. Suspending
(not deleting) is the reversible lifecycle action the exam distinguishes.

**Rollback:** delete the Google Workspace objects you created here (organizational unit, group, retention rule, hold, or DLP rule) from the Admin console / Vault — these admin-plane objects are not removed by the project-level Cleanup lab; release any legal hold before deleting its data.

### Lab 4.9 — Workspace: organizational units *(Workspace 1.2)*

```text
Admin console → Directory → Organizational units → Create OU
"lab-ou" under the root.
```

**Expected result:** `lab-ou` appears in the OU tree. Policies applied to
an OU inherit to users in it — the same downward inheritance as Google
Cloud's resource hierarchy, applied to people.

**Rollback:** delete the Google Workspace objects you created here (organizational unit, group, retention rule, hold, or DLP rule) from the Admin console / Vault — these admin-plane objects are not removed by the project-level Cleanup lab; release any legal hold before deleting its data.

### Lab 4.10 — Workspace: groups, domains, and resources *(Workspace 1.3–1.5)*

```text
Admin console → Directory → Groups → Create group "lab-team";
  Account → Domains → Manage domains (verify state);
  Directory → Buildings and resources → add a calendar resource.
```

**Expected result:** the group listed with a member count, the primary
domain shown **Verified**, and a bookable resource in Calendar. Groups are
the unit access should be granted to — never individual users.

**Rollback:** delete the Google Workspace objects you created here (organizational unit, group, retention rule, hold, or DLP rule) from the Admin console / Vault — these admin-plane objects are not removed by the project-level Cleanup lab; release any legal hold before deleting its data.

### Lab 4.11 — Workspace: core services *(Workspace 2.1–2.7)*

```text
Admin console → Apps → Google Workspace → Gmail (routing, compliance),
  Drive and Docs (sharing settings), Calendar, Meet, Chat. The Gemini/
  generative-AI settings (2.6) live under the same Apps panel.
```

**Expected result:** each service shows an **ON/OFF for everyone or by
OU** toggle. Service state is set per OU — the mechanism that lets a
policy differ by department.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.12 — Workspace: data governance and compliance *(Workspace 3.1–3.5)*

```text
Vault (vault.google.com) → create a retention rule and a hold;
  Admin console → Security → Data protection → create a DLP rule that
  detects a credit-card pattern in Drive; Drive trust rules; data export.
```

**Expected result:** a Vault retention rule listed, and a DLP rule that
shows a match count after a test document is added. DLP and Vault are the
governance controls the exam weights.

**Rollback:** delete the Google Workspace objects you created here (organizational unit, group, retention rule, hold, or DLP rule) from the Admin console / Vault — these admin-plane objects are not removed by the project-level Cleanup lab; release any legal hold before deleting its data.

### Lab 4.13 — Workspace: security policies and access *(Workspace 4.1–4.3)*

```text
Admin console → Security → Authentication → 2-step verification
  (enforce for an OU); → Security → Overview and the security
  investigation tool; Apps → review third-party app access.
```

**Expected result:** 2SV shows **Enforced** for the chosen OU, and the
investigation tool returns login events. Enforcing 2SV by OU is the
single highest-value Workspace security control.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.14 — Workspace: browsers and endpoints *(Workspace 5.1–5.2)*

```text
Admin console → Devices → Mobile & endpoints (set a mobile policy);
  → Devices → Chrome → Settings (a browser policy).
```

**Expected result:** a mobile-management policy and a Chrome policy each
show **applied to** an OU. Endpoint policy inherits down the OU tree, same
as service state.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.15 — Workspace: monitoring and troubleshooting *(Workspace 6.1–6.4)*

```text
Admin console → Reporting → Reports and Audit logs (Login, Drive, Admin);
  Reporting → check email log search for a specific message.
```

**Expected result:** audit log entries for the actions taken in the labs
above, and an email-log-search result for a test message. The audit logs
are where "who did this?" is answered for the collaboration environment.

**Rollback:** None — read-only; this lab only inspects state and makes no changes, so there is nothing to revert.

### Lab 4.16 — Negative test and cleanup

Prove a BigQuery `WHERE` clause alone does not control cost — dry-run an
unfiltered scan of a large public table:

```bash
bq query --use_legacy_sql=false --dry_run \
 'SELECT * FROM `bigquery-public-data.wikipedia.pageviews_2020` WHERE wiki = "en"'
```

**Expected result:** a **very large** bytes-scanned figure (tens of GB),
because `pageviews_2020` is huge and the `wiki` filter does not prune an
unpartitioned column. **Do not run it without `--dry_run`.** This is why
Data Practitioners dry-run first.

```bash
bq rm -r -f -d "${PROJECT_ID}:dp_lab"
gcloud projects delete "$PROJECT_ID" --quiet
```

**Expected result:** the dataset removed and the project
`DELETE_REQUESTED`. (Workspace tenants are cleaned up in the Admin console
by suspending the test user and deleting the lab OU/group.)

**Rollback:** None additional — this lab performs the chapter teardown itself, deleting the resource group / project and every resource created in the chapter, so there is nothing left to revert.

## Lab Verification

Complete this sign-off once the levels have been confirmed from Google's
page and the dry-run cost difference observed. Until then, the lab is
unverified.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

Beyond Cloud Engineer, the associate tier holds **Google Workspace
Administrator** — which covers the collaboration suite rather than Google
Cloud Platform, and sits at associate level, a placement worth confirming
because the program's lack of exam codes hides re-leveling — and **Data
Practitioner**, the practitioner-level on-ramp to the professional data
certifications. All three are $125, two hours, and valid three years, with
no prerequisites. They serve genuinely different jobs, so choose by the
product surface you work on rather than collecting them. Because the Next
'26 refresh names the data and analytics stack directly, the data exam
guides are the ones most worth re-reading before committing study time.

- [ ] Can name the three associate certifications and their product
      surfaces.
- [ ] Knows Workspace Administrator is associate-level and why that needs
      confirming.
- [ ] Can place Data Practitioner relative to the professional data track.
- [ ] Uses `--dry_run` before any BigQuery query.
- [ ] Knows why a Workspace tenant is a poor experimentation target.
- [ ] Completed the hands-on lab, including the unfiltered-query dry-run
      negative test.
