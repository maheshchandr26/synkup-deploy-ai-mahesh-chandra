
# Campus Placement Notice Extractor

An AI-powered tool that extracts structured information
from unstructured campus placement notices.

## Objective

Convert placement announcements into structured,
consistent and usable information.

## Planned Information

- Company name
- Job role
- Eligibility criteria
- Required CGPA
- Salary package
- Location
- Application deadline

## Technology Stack

- Python
- Generative AI
- Pydantic
- Pytest

## Project Status

Day 1 - Initial repository setup.

## Developer

Mahesh Chandra

## Getting Started

### Requirements

- Python 3.13
- Git
- Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/maheshchandr26/synkup-deploy-ai-mahesh-chandra.git
cd synkup-deploy-ai-mahesh-chandra
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure the API key

Copy `.env.example` to `.env`.

Windows:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Add your Gemini API key to `.env` using the variable name
shown in `.env.example`.

Never commit `.env` or share your API key.

### 5. Run the extraction

Place your PDF in `01-inputs/`.

Run:

```bash
python -m src.extract
```

### 6. Run automated tests

```bash
python -m pytest -q
```

### Project Structure

```text
01-inputs/       Input placement PDFs
src/             Extraction implementation
tests/           Automated tests
scripts/         Evaluation and utility scripts
docs/            Specifications and findings
weekly/          Weekly progress reports
```

### Troubleshooting

- Missing dependencies: run `pip install -r requirements.txt`.
- Missing API key: check your local `.env` file.
- API unavailable: check Gemini API availability and retry later.
- Invalid PDF: check that the file is readable and supported.
- Tests failing: run `python -m pytest -q` and inspect the failure.
