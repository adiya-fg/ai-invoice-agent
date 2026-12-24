# Progress Log

## Lesson 1: Project setup
- What I did: 
    - Set up the python project structure for the  IDP system.
- What I learned:
    - How to structure a Python project and test it with pytest.
- Problems I hit:
    I used source command to active virtual environment for python but it failed, Because the command for Github was not installed on my machine.

    I got failed to check version of application with python. 
    reason I have created version data in different module.

    - `source .venv/Scripts/activate` failed because `source` is a Bash command and
    my terminal was Shellscript. Fix: use `.venv/Scripts/Activate.ps1` or
    switch to Git bash.

    -The smoke test could not find `invoice_agent.__version__` because I had put it in 
    `idp/__init__.py`. Fix: move it to `invoice_agent.__init__.py` 
