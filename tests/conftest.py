from pathlib import Path

import pytest
from copier import run_copy
from faker import Faker

PROJECT_DIR = Path(__file__).resolve().parent.parent

__all__ = (
    "generated_app",
    "generated_lib",
)


@pytest.fixture()
def common_inputs(faker: Faker) -> dict:
    return {
        "project_name": faker.catch_phrase(),
        "author_name": faker.name(),
        "author_email": faker.email(),
        "github_username": faker.user_name(),
    }


@pytest.fixture()
def generated_app(tmp_path: Path, common_inputs: dict) -> dict:
    """
    Generate an application project from the template.

    This fixture uses randomized answers (via faker).
    To reproduce a similar project manually from the repository root, run:

        rm -rf ./test-app && uv run copier copy . ./test-app \
            --defaults --trust --skip-tasks \
            -d project_type=Application \
            -d project_name=test-app \
            -d github_username=testuser \
            -d author_name="Test Author" \
            -d author_email=test@example.com
    """
    inputs = {
        **common_inputs,
        "project_type": "Application",
    }

    result = run_copy(
        src_path=str(PROJECT_DIR),
        dst_path=str(tmp_path),
        data=inputs,
        defaults=True,
        unsafe=True,
    )

    return {
        "path": tmp_path,
        "inputs": inputs,
        "answers": result.answers.user,
    }


@pytest.fixture()
def generated_lib(tmp_path: Path, common_inputs: dict) -> dict:
    """
    Generate a library project from the template.

    This fixture uses randomized answers (via faker).
    To reproduce a similar project manually from the repository root, run:

        rm -rf ./test-lib && uv run copier copy . ./test-lib \
            --defaults --trust --skip-tasks \
            -d project_type=Library \
            -d project_name=test-lib \
            -d github_username=testuser \
            -d author_name="Test Author" \
            -d author_email=test@example.com
    """
    inputs = {
        **common_inputs,
        "project_type": "Library",
    }
    result = run_copy(
        src_path=str(PROJECT_DIR),
        dst_path=str(tmp_path),
        data=inputs,
        defaults=True,
        unsafe=True,
    )

    return {
        "path": tmp_path,
        "inputs": inputs,
        "answers": result.answers.user,
    }
