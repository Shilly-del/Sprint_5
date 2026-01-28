# test_debug_params.py
import pytest

def test_parametrized(incorrect_email):
    assert isinstance(incorrect_email, str)
    