# playwright-automation

Python 3.12, pytest and Playwright run the browser suite. The optional OpenAI planner generates structured JSON drafts for human review.

## Setup and test

From the repository root on macOS or Linux run

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest
```

On Windows use `py -3.12 -m venv .venv` and activate with `.venv\Scripts\Activate.ps1` in PowerShell.

- Run `python -m pytest unit` for offline planner tests.
- Run `python -m pytest tests --headed` to watch Chromium.
- Open `report.html` for results. Failed browser tests retain screenshots and traces in `test-results/`. Use `python -m playwright show-trace path/to/trace.zip` to inspect a trace.
- For application tests set BASE_URL and use `page.goto("/")`. The signup examples load local HTML and never contact your app.

GitHub Actions tests pushes to main, pull requests and manual runs. Download the playwright-report artifact within seven days.

## Generate a test plan

Set OPENAI_API_KEY through your shell or secret manager. AI_MODEL defaults to gpt-4.1-mini. Only this command sends your requirement to OpenAI and may incur charges. Use synthetic examples without credentials or personal information.

```sh
python planner.py "Require a valid email before accepting a subscription."
```

Supply up to 4,000 characters. Review the assumptions, priorities, steps and expected results in test-plans/draft-*.json before writing tests. Pydantic validates up to ten scenarios. Drafts stay out of Git and are never executed.
