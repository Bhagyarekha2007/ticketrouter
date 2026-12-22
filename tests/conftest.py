
import pytest
from app.predictor import TicketPredictor

@pytest.fixture(autouse=True)
def skip_real_model(monkeypatch):
    monkeypatch.setattr(TicketPredictor, "__init__", lambda self, *args, **kwargs: None)
