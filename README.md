# Candidate Transformer

## Overview

Candidate Transformer is a Python-based data transformation pipeline that combines candidate information from multiple sources into a single canonical profile.

This project was developed as part of the Eightfold Engineering Intern Assignment.

The system ingests:

- Structured Source: Recruiter CSV
- Unstructured Source: Resume Text

It normalizes the extracted information, merges conflicting values using source priority, tracks provenance, assigns confidence scores, validates the output, and generates a canonical JSON profile.

---

## Features

- Parse structured recruiter CSV
- Parse unstructured resume text
- Email normalization
- Phone number normalization (E.164)
- Skill normalization
- Merge multiple sources
- Source priority conflict resolution
- Provenance tracking
- Confidence scoring
- Configurable output projection
- Output validation
- Canonical JSON generation

---

## Project Structure

```
candidate-transformer/
│
├── src/
│   ├── parser.py
│   ├── extractor.py
│   ├── normalizer.py
│   ├── canonical.py
│   ├── merger.py
│   ├── confidence.py
│   ├── projection.py
│   ├── validator.py
│   └── main.py
│
├── inputs/
│   ├── recruiter.csv
│   └── resume.txt
│
├── outputs/
│   └── final_candidate.json
│
├── config/
│   ├── default.json
│   └── custom.json
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

## Installation

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python -m src.main
```

---

## Input Sources

### Structured

Recruiter CSV

Contains

- Name
- Email
- Phone
- Current Company
- Job Title

### Unstructured

Resume Text

Contains

- Skills
- Experience
- Education
- Email
- Phone

---

## Processing Pipeline

```
Recruiter CSV
        \
         \
          Parser
         /
Resume TXT
        |
   Extractor
        |
  Normalizer
        |
Canonical Profile
        |
 Merge Engine
        |
Confidence Engine
        |
 Projection
        |
 Validator
        |
 Final JSON
```

---

## Merge Strategy

- Recruiter CSV has higher priority.
- Resume supplements missing information.
- Duplicate skills are removed.
- Missing values remain null.

---

## Confidence Strategy

Source confidence

| Source | Confidence |
|---------|------------|
| Recruiter CSV | 0.95 |
| Resume | 0.80 |

Overall confidence is calculated as the average confidence of populated fields.

---

## Assumptions

- Recruiter CSV contains reliable structured information.
- Resume follows a readable text format.
- Skills are extracted using keyword matching.
- Phone numbers belong to India.
- Duplicate skills are removed.

---

## Edge Cases Handled

- Missing email
- Missing phone
- Duplicate skills
- Empty resume
- Missing education
- Invalid phone numbers
- Missing optional fields

---

## Output

The generated canonical profile is saved to

```
outputs/final_candidate.json
```

---

## Future Improvements

- PDF Resume Parsing
- DOCX Resume Parsing
- LinkedIn API Integration
- GitHub API Integration
- NLP based Skill Extraction
- Better Conflict Resolution
- Machine Learning Confidence Model

---

## Author

Sushmita Vishwakarma