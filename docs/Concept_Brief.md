# NephroGuard AI
Early kidney health follow-up | Siddhartha V Hosamani

Bio+AI Bengaluru Salon #1 | 12 December 2026

## The problem

An estimated 788 million adults aged 20+ had chronic kidney disease (CKD) in 2023 (GBD 2023 analysis, Lancet 2025). Fragmented lab histories and missed repeat testing can make early recognition and follow-up difficult. The first target is a clinic workflow, not a new diagnostic test.

## Proposed solution

A privacy-conscious decision-support workspace that organizes reported eGFR and urine albumin-to-creatinine ratio (ACR), highlights changes and missing observations, and gives clinicians a transparent review queue. Local AI-assisted report extraction and explanations are future work.

## Prototype available today

Offline HTML demo: four fictional cases, trend visualization, threshold-based review flags, missing-data reminders and CSV export. No trained AI model, patient records, validated risk scores or automated diagnosis.

## Research question

Can a transparent, low-cost follow-up workflow improve completion of indicated kidney tests and clinician review without excessive false alerts?

## First validation steps

Interview nephrologists and primary-care teams; agree on a clinician-defined reference standard; test extraction and alert accuracy on approved de-identified data; evaluate false alerts, missed cases, follow-up completion, usability and subgroup performance before any deployment.

## Collaboration sought

A clinical mentor, a data/ML collaborator and advice on ethically governed datasets. Start with a small supervised feasibility study. Proposed users: primary-care clinics, diagnostic labs and community screening programmes.

## Clinical guardrail

KDIGO recommends assessing both GFR and urine albumin in at-risk people and confirming abnormalities. Chronicity requires evidence over at least three months; one result is not a diagnosis. This concept is not for clinical use.

## References

- [GBD 2023 CKD analysis | Lancet (2025)](https://pubmed.ncbi.nlm.nih.gov/41213283/)
- [KDIGO 2024 CKD guideline](https://kdigo.org/guidelines/ckd-evaluation-and-management/)

Research concept only / Synthetic data.
