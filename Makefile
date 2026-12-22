PYTHONVERSION   = >=3.12,<3.15

# environment management
.venv:  ## Install required Python, create Python virtual environment, and install package requirements
	@uv python install "$(PYTHONVERSION)"
	@uv venv --python "$(PYTHONVERSION)"
	@uv sync --group dev
	@uv run prek install

.PHONY: init
init: clean-python .venv  ## Clean docs build directory, Python virtual environment, and initialize Python virtual environment

.PHONY: sync
sync:  ## Sync package requirements
	@uv sync

.PHONY: clean-python
clean-python:
	rm -rf .venv/ uv.lock

.PHONY: test
test: .venv  ## Run code tests and coverage
	@uv run pytest

.PHONY: reuse
reuse:  ## Run code reuse checks
	@uv run reuse lint