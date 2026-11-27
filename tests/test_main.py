"""Tests for Sequence Quiz Game. Run with: pytest"""
from pathlib import Path


def test_entry_point_exists():
    assert (Path(__file__).parent.parent / "main.py").exists()


# TODO: add a test for each function
