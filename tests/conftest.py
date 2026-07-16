import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest

from app import create_app, storage


@pytest.fixture
def client():
    app = create_app()
    storage.reset()
    return app.test_client()
