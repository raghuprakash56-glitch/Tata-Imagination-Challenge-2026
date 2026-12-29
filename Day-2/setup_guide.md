# Day 2 – IDE, Python Runtime and Git Setup

## Objective
Install a Python runtime, a code editor/IDE and Git, then verify each installation.

## 1. Install Python
1. Download Python 3 from https://www.python.org/downloads/
2. On Windows, enable **Add Python to PATH** in the installer if offered.
3. Open a new terminal and run:

```bash
python --version
python -m pip --version
``

If Windows does not recognise `python`, try `py --version` and `py -m pip --version`.

## 2. Install an IDE / editor
Recommended: Visual Studio Code – https://code.visualstudio.com/

1. Download and install Visual Studio Code.
2. Open it and install the Microsoft Python extension.
3. Open the challenge folder.
4. Select the installed Python interpreter.
5. Create and run a file named `hello.py`.

Alternative: Python IDLE, which is included with many Python installations.

## 3. Install Git
1. Download Git from https://git-scm.com/downloads
2. Install using the recommended settings.
3. Open a new terminal and run:

```bash
git --version
```

Optional identity configuration (replace with your own details):

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
``

Never put passwords, access tokens or private credentials in this repository.

## 4. Verify Python execution
Create `hello.py`:

```python
print("Hello, Python!")
print("My first program runs successfully.")
``

Run it from the terminal:

```bash
python hello.py
``

Expected output:

```text
Hello, Python!
My first program runs successfully.
``

## 5. Record evidence
Enter your actual command outputs in `environment_verification.md`. Attach screenshots showing successful checks.
