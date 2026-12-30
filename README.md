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

GitHub Actions tests pushes to main, pull requests and manual runs. Download each playwright-report-<browser> artifact within seven days.

## Generate a test plan

Set OPENAI_API_KEY through your shell or secret manager. AI_MODEL defaults to gpt-4.1-mini. Only this command sends your requirement to OpenAI and may incur charges. Use synthetic examples without credentials or personal information.

```sh
python planner.py "Require a valid email before accepting a subscription."
```

Supply up to 4,000 characters. Review the assumptions, priorities, steps and expected results in test-plans/draft-*.json before writing tests. Pydantic validates up to ten scenarios. Drafts stay out of Git and are never executed.

## Framework guide

| Command | Coverage |
| --- | --- |
| `python -m pytest -m smoke` | Critical signup path |
| `python -m pytest -m regression` | All signup cases including smoke |
| `python -m pytest unit` | Planner and settings without a browser |
| `python -m pytest` | All tests, Chromium by default |

For cross-browser runs install engines with `python -m playwright install chromium firefox webkit`, then run `python -m pytest tests --browser chromium --browser firefox --browser webkit`. CI runs each engine separately.

### Configure a target

Set environment variables in the shell. Local runs default to the bundled signup example. TEST_ENV selects local, qa or staging. Set LOCAL_BASE_URL, QA_BASE_URL or STAGING_BASE_URL for that environment. BASE_URL overrides the selected URL. QA and staging require a URL. ACTION_TIMEOUT_MS defaults to 10000 for page actions. Playwright assertions keep their own timeout.

### Add a browser flow

1. Put locators and actions in a page object under `framework/pages/`. Use `signup.py` as an example.
2. Add a function-scoped fixture in `tests/conftest.py` using the isolated `page` fixture. For a real app navigate with `page.goto("/your-route")`. Only the signup fixture loads `tests/data/signup.html`.
3. Add observable assertions under `tests/ui/`. Mark browser tests with `regression` and critical paths with both `smoke` and `regression`. Use synthetic data and review AI drafts before implementing scenarios.

### Elements and login credentials

Keep each screen's locators in its page object's constructor and actions in its methods. A future LoginPage belongs in `framework/pages/login.py`. Confirm its locators against the real screen first.

Request the `login_credentials` fixture only in tests that need it. Pass its `.username` and `.password` to the login action. The fixture reads the following shell variables on demand.

| TEST_ENV | Username | Password |
| --- | --- | --- |
| local | LOCAL_LOGIN_USERNAME | LOCAL_LOGIN_PASSWORD |
| qa | QA_LOGIN_USERNAME | QA_LOGIN_PASSWORD |
| staging | STAGING_LOGIN_USERNAME | STAGING_LOGIN_PASSWORD |

Use a dedicated test account. Inject values through your shell or secret manager. No .env file is loaded automatically. For CI, create matching GitHub environment secrets and map them only into a trusted login test job. The current demo workflow needs no secrets. Verify the target URL before entering credentials. Disable tracing and screenshots for sensitive flows with `--tracing off --screenshot off` and avoid logging account values.
