"""Small helper for the tests: runs a MiniZinc model and returns its solution."""
import json
import shutil
import subprocess

import pytest

needs_minizinc = pytest.mark.skipif(
    shutil.which("minizinc") is None, reason="MiniZinc is not installed")


def solve(model, data):
    """Return the last solution as a dictionary, or None if there is none.

    data is a dictionary with the parameters. Text values are used as they are,
    which allows enum names.
    """
    dzn = " ".join(
        f"{name} = {value if isinstance(value, str) else json.dumps(value)};"
        for name, value in data.items())
    result = subprocess.run(
        ["minizinc", "--solver", "gecode", "--output-mode", "json", model, "-D", dzn],
        capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    if "UNSATISFIABLE" in result.stdout:
        return None
    solutions = result.stdout.split("----------")
    assert "==========" in result.stdout, "the solver did not prove that the solution is optimal"
    return json.loads(solutions[-2])
