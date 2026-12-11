# NephroGuard AI

**Detect early. Protect kidneys.**

A biomedical engineering research prototype exploring better kidney screening follow-up through transparent longitudinal laboratory data review.

Developed for discussion by Siddhartha V Hosamani, Biomedical Engineering student, Bengaluru. AI-assisted prototyping was used.

> Research and education only. All records are fictional. This prototype is rule-based, not a trained AI model, and is not clinically validated. It must not be used for diagnosis or treatment.

## Demo

GitHub Pages URL (once enabled): https://sidduvhosamani.github.io/NephroGuard-AI/

Alternatively, open `index.html` locally in a modern browser. No server, API key, account or installation is needed.

## Optional live AI lab

[Run the local AI-enabled research lab](ai-local/README.md) with Python and a privately supplied compatible API key. It sends only built-in fictional reports, and the external model output is unverified. Provider compatibility and live credentials have not yet been tested. GitHub Pages continues to host the original offline demo.

## Problem and current prototype

Fragmented laboratory records and missed repeat testing can delay recognition and follow-up of kidney disease. The prototype organizes fictional eGFR and urine albumin-to-creatinine ratio (ACR) results, visualizes trends, highlights review thresholds and missing measurements, and exports fictional data as CSV. It cannot establish a diagnosis or exclude disease.

## Research roadmap

1. Interview nephrologists and primary-care teams about follow-up bottlenecks.
2. Define a clinician-reviewed reference standard and governance process.
3. Evaluate verified report extraction and local AI-assisted explanations.
4. Measure extraction accuracy, alert performance, usability and subgroup performance using appropriately governed data.
5. Evaluate workflow impact before considering clinical deployment.

## Documentation

- [Concept brief](docs/Concept_Brief.md)
- [Medical and data disclaimer](DISCLAIMER.md)
- [Contribution guidance](CONTRIBUTING.md)

## Technology

HTML, CSS and vanilla JavaScript; client-side rendering and synthetic sample records. The static demo has no backend or external AI service. The separate optional live AI lab uses a local Python gateway.

## References

- [KDIGO 2024 CKD guideline](https://kdigo.org/guidelines/ckd-evaluation-and-management/)
- [Global Burden of Disease 2023 CKD analysis, The Lancet (2025)](https://pubmed.ncbi.nlm.nih.gov/41213283/)

## Collaboration

Clinical mentors, biomedical engineers and AI researchers are welcome to propose improvements through GitHub issues. Please do not share patient records or confidential information.

Licensing terms have not yet been selected by the repository owner.
