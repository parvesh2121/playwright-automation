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
- Run `python -m pytest tests/ui --headed` to watch Chromium.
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
| `python -m pytest -m smoke` | Critical signup, login and checkout flows |
| `python -m pytest -m regression` | All browser cases including locator checks |
| `python -m pytest unit` | Planner and settings without a browser |
| `python -m pytest` | All tests, Chromium by default |

For cross-browser runs install engines with `python -m playwright install chromium firefox webkit`, then run `python -m pytest tests/ui --browser chromium --browser firefox --browser webkit`. CI currently runs Chromium only.

### Configure a target

Set environment variables in the shell. Local runs default to the bundled signup and shop examples. TEST_ENV selects local, qa or staging. Set LOCAL_BASE_URL, QA_BASE_URL or STAGING_BASE_URL for that environment. BASE_URL overrides the selected URL. QA and staging require a URL. ACTION_TIMEOUT_MS defaults to 10000 for page actions. Playwright assertions keep their own timeout.

### Add a browser flow

1. Define elements in `framework/locators/<screen>_locators.py` and bind them in `framework/pages/<screen>_page.py`. Keep interactions in page methods.
2. Add a function-scoped fixture in `tests/conftest.py` using the isolated `page` fixture. For a real app navigate with `page.goto("/your-route")`. Only the signup fixture loads `tests/data/signup.html`.
3. Add observable assertions under `tests/ui/`. Mark browser tests with `regression` and critical paths with both `smoke` and `regression`. Use synthetic data and review AI drafts before implementing scenarios.

### Elements and login credentials

Each screen has a separate locator file. For example, edit `LoginLocators.LOGIN_BUTTON` in `framework/locators/login_locators.py` to update the button across all login tests. Each Element stores a description, primary Selector and optional review candidates. Supported kinds are role, label, placeholder, test_id, text, id, class, css and xpath. Use raw IDs and class names without prefixes. Only primary selectors drive actions. Run `python -m pytest tests/ui/test_locators.py` to verify candidate identity. Metadata can be exported with `dataclasses.asdict` for AI review.

The shop tests under `tests/ui/shop/` use local HTML and a synthetic account fixture scoped to that folder. They never use real credentials or submit orders externally. Replace demo selectors after inspecting the target application and put live tests outside the demo folder. The planner lives in `framework/ai/planner.py` and the existing CLI still works.

Request the `login_credentials` fixture only in tests that need it. Pass its `.username` and `.password` to the login action. The fixture reads the following shell variables on demand.

| TEST_ENV | Username | Password |
| --- | --- | --- |
| local | LOCAL_LOGIN_USERNAME | LOCAL_LOGIN_PASSWORD |
| qa | QA_LOGIN_USERNAME | QA_LOGIN_PASSWORD |
| staging | STAGING_LOGIN_USERNAME | STAGING_LOGIN_PASSWORD |

Use a dedicated test account. Inject values through your shell or secret manager. No .env file is loaded automatically. For CI, create matching GitHub environment secrets and map them only into a trusted login test job. The current demo workflow needs no secrets. Verify the target URL before entering credentials. Disable tracing and screenshots for sensitive flows with `--tracing off --screenshot off` and avoid logging account values.

## Live Chromium practice

Run `python -m pytest tests/practice --browser chromium` to check the [Rahul Shetty Academy directory](https://rahulshettyacademy.com/practice). The test switches between Web Automation and API Testing and resets the filters. It requires network access and no credentials. Default discovery and CI use tests/ui and unit only. Explicitly running the entire tests directory includes live tests.
