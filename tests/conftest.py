import os
from pathlib import Path

import pytest


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, browser_type):
    system = Path("/usr/bin/chromium")
    if (browser_type.name == "chromium" and system.exists()
            and not Path(browser_type.executable_path).exists()):
        return {**browser_type_launch_args, "executable_path": str(system)}
    return browser_type_launch_args


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    if url := os.getenv("BASE_URL"):
        return {**browser_context_args, "base_url": url}
    return browser_context_args
