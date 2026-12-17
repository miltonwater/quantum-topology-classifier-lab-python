# Before submitting

## Commands to test

From a terminal, clone into a fresh location so this checks what a reviewer gets from GitHub. Use the branch you intend to submit.

```powershell
git clone https://github.com/miltonwater/quantum-topology-classifier-lab-python.git
cd quantum-topology-classifier-lab-python
quarto check
quarto render docs
quarto preview docs
```

- [ ] Compare the fresh clone with the [README](README.md) and [setup guide](docs/setup.qmd). Make sure the requirements and commands agree.
- [ ] Confirm the docs build creates `docs/_site/index.html`. In the preview, open Setup, Troubleshooting, and References. Press **Ctrl+C** to stop the preview.

## Test the notebook you’re submitting

- [ ] **Python/Jupyter:** In Windows PowerShell, boot a fresh environment with the commands below. Install any additional dependencies named by the notebook; JupyterLab alone is not the full project environment.
- [ ] **RStudio/Quarto, if used:** Open the [RStudio project](notebooks/quantum-topology-classifier-lab-python.Rproj). Confirm the working directory is `notebooks/`. Run `renv::restore()` only if the project has a committed `renv.lock`.
- [ ] Restart the kernel and run the submitted notebook from top to bottom. Check that the documented inputs are available, no cells rely on your personal file paths, and the expected plots or results appear. For notes that aren’t intended to execute, preview the document instead.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install jupyterlab
.\.venv\Scripts\python.exe -m jupyterlab
```

## Final hand-in

- [ ] Check each reused claim, figure, dataset, and code example for an inline citation and a matching entry in [SOURCES.md](SOURCES.md). Keep uncleared course material and private information out of the submission.
- [ ] Open the exact link or files you’ll hand in. Check access, navigation, and any required figures or outputs. Run `git status --short` to catch files that were unintentionally left out; don't commit `.venv` or the generated docs site.

## Later: web interface

- [ ] Prototype a loading indicator or status bar. Show determinate progress when available, and loading, buffering, or streaming status otherwise. Verify the pressed state, completion and error messages, reduced-motion behavior, and screen-reader announcements. See [web UI conventions](skills/NAMING_CONVENTIONS.md).
