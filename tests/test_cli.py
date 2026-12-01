import json, subprocess, sys

def run(*args):
    out = subprocess.run([sys.executable, "-m", "app.cli", *args], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)

def test_cli_add():
    assert run("add", "2", "3")["result"] == 5

def test_cli_subtract():
    assert run("subtract", "5", "3")["result"] == 2

def test_cli_multiply():
    assert run("multiply", "3", "4")["result"] == 12
