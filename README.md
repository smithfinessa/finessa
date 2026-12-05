# FINESSA

FINESSA is the long-term plan for a lifelike, full-body tutor that can live inside other apps. **Justice Gateway** is the working Flask application in this repository today: a controlled-access legal-research product and case-workflow prototype for local evaluation with sample data. It provides legal information, not legal advice. It is not a complete nationwide legal authority database.

## What is in this checkout

- A browser-based text assistant with a static FINESSA presenter image. The assistant uses rules and a local index, not a live voice or animation pipeline.
- SQLite case workspaces, evidence and discovery tracking, and draft DOCX generation. Draft citations are limited to authorities marked filing-ready; drafts still require review.
- A jurisdiction directory, seeded reference records, source-verification screens, and online legal search providers. A directory entry is not a verified legal collection. Only the bundled data is available locally; nationwide offline research is not implemented.
- Shared-password access for local evaluation, not production user accounts or tenant separation. Pricing screens and configuration are not a validated billing system.

## Run locally

**Reviewing an unmerged pull request?** Follow the preview checkout command in the pull request description, then start below at `python -m venv .venv`. The default clone command checks out `main`, not the proposed changes.

Use Python 3.13, the version configured in GitHub Actions. For Android/Termux, see [the setup script](scripts/termux_setup.sh).

```bash
git clone https://github.com/smithfinessa/finessa.git
cd finessa
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
# Set a unique FINESSA_SECRET and FINESSA_ACCESS_PASSWORD in .env.
python scripts/init_db.py
python app.py
```

Open [Justice Gateway](http://127.0.0.1:5000), try the text assistant at `/assistant`, and check `/health`. Keep the server on localhost and use fictional cases. Provider keys in [the example environment file](.env.example) are optional for the local demo. Never commit private records, credentials, or face and voice source materials.

## Test and navigate

```bash
python -m unittest discover -s tests -v
```

- `app.py`, `templates/`, `static/`: Flask routes and browser UI
- `services/`, `providers/`: case workflows and legal research
- `schema.sql`, `seed.py`, `migrations/`: database and reference data
- `scripts/`, `tests/`, `.github/workflows/`: setup and verification
- [Roadmap and acceptance checks](docs/ROADMAP.md)
- [Public launch gates](docs/legal/PUBLIC_LAUNCH_GATES.md)

Put packaged builds in GitHub Releases, not in the source tree. Keep experiments on branches until they have a working entry point and tests.
