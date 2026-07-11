import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from auth import hash_password, check_password


def test_hash_is_not_plain_text():
    """Hashed result must differ from the plain-text input."""
    hashed = hash_password('mysecret')
    assert hashed != 'mysecret'
    assert isinstance(hashed, str)
    assert len(hashed) > 0


def test_correct_password_returns_true():
    """check_password must return True when the plain text matches."""
    hashed = hash_password('correct_password')
    assert check_password(hashed, 'correct_password') is True


def test_wrong_password_returns_false():
    """check_password must return False when the plain text does not match."""
    hashed = hash_password('correct_password')
    assert check_password(hashed, 'wrong_password') is False


def test_different_hashes_for_same_input():
    """generate_password_hash uses a random salt — two hashes of the same input differ."""
    h1 = hash_password('same')
    h2 = hash_password('same')
    assert h1 != h2
