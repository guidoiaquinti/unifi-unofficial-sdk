# Every target runs the same program that the workflows run. Filters: SERVICE=network LANG_TARGET=go
SERVICE ?=
LANG_TARGET ?=
WORKERS ?= 4

export PYTHONPATH := tools
CLI := uv run python -m unifi_sdks
FILTERS := $(if $(SERVICE),--service $(SERVICE)) $(if $(LANG_TARGET),--language $(LANG_TARGET))
PYTEST := uv run pytest -q -p no:cacheprovider -n $(WORKERS) --dist loadgroup
# With a service, only the contract tests apply, because the others do not belong to one service.
SDK_TESTS := $(if $(SERVICE),tests/sdks/test_contracts.py --service $(SERVICE),tests/sdks --deselect tests/sdks/test_simulation.py)

.PHONY: help bootstrap discover sync generate lint test-tools test-sdks test-version test coverage verify package footprint audit lint-workflows \
	release-plan release-dry-run simulate-update launch-check placeholders demo

help: ## List the targets
	@grep -E '^[a-z-]+:.*##' $(MAKEFILE_LIST) | sed 's/:.*## /\t/' | expand -t 20

bootstrap: ## Install dependencies, download the locked contracts and generate every client
	uv sync --quiet --locked
	npm ci --prefix sdks/typescript --silent --no-audit --no-fund --ignore-scripts
	cd sdks/go && go mod download
	cd sdks/rust && cargo fetch --quiet --locked
	$(CLI) restore
	$(CLI) generate

discover: ## Compare the live official index with the lock
	$(CLI) discover

sync: ## Lock the current official contracts
	$(CLI) sync $(FILTERS)

generate: ## Regenerate clients from the locked contracts
	$(CLI) generate $(FILTERS)

lint: ## Check the tools and the handwritten code
	uv run ruff check .
	uv run ruff format --check .
	test -z "$$(gofmt -l sdks/go tools/surface)"
	cd sdks/go && go vet ./...
	cd sdks/rust && cargo fmt --check && cargo clippy --quiet --all-targets --locked -- -D warnings

lint-workflows: ## Check the workflows for mistakes and security problems
	actionlint
	uv run zizmor --quiet --persona=pedantic .

test-tools: ## Test the generator and the automation
	$(PYTEST) tests/tools

test-sdks: ## Test the clients against mock servers
	$(PYTEST) $(SDK_TESTS) $(if $(LANG_TARGET),-k $(LANG_TARGET))

# The SDK runs on VERSION. The tools keep running on their own versions.
VERSIONED_go = PATH="$$(GOTOOLCHAIN=go$(VERSION) go env GOROOT)/bin:$$PATH" GOTOOLCHAIN=local
VERSIONED_python = SDK_PYTHON=$(VERSION)
VERSIONED_rust = RUSTUP_TOOLCHAIN=$(VERSION)
VERSIONED_typescript = SDK_NODE="npx --yes node@$(VERSION)"

test-version: ## Test one language on another version: LANG_TARGET=python VERSION=3.11
	$(if $(filter rust,$(LANG_TARGET)),rustup toolchain install $(VERSION) --profile minimal)
	$(VERSIONED_$(LANG_TARGET)) $(PYTEST) tests/sdks/test_clients.py tests/sdks/test_contracts.py -k $(LANG_TARGET)

test: $(if $(SERVICE)$(LANG_TARGET),,test-tools) test-sdks ## Run the tests that the filters select

coverage: ## Write build/compatibility.md. Fails if an operation is missing or untested
	$(CLI) coverage

verify: lint lint-workflows test coverage ## Everything a pull request must pass, except the simulation

package: ## Build the publishable files into dist/
	$(CLI) package $(if $(LANG_TARGET),--language $(LANG_TARGET))

footprint: ## Measure package size, import time and code per service
	$(CLI) footprint

audit: ## Measure the locked contracts, as JSON
	@$(CLI) audit

release-plan: ## Say what the next release run would do, using the real state branch
	$(CLI) state-open
	$(CLI) release-prepare

release-dry-run simulate-update: ## Run the whole loop on fixtures, with local registries
	@$(MAKE) --no-print-directory -j 2 simulate-changes simulate-failures

simulate-%:
	$(CLI) simulate --part $*

launch-check: ## Report which owner setup steps remain
	$(CLI) launch-check

placeholders: ## Write the empty packages that the owner uploads once, before the first release
	$(CLI) placeholders

demo: ## Call a local mock console from all four languages
	$(PYTEST) tests/sdks/test_examples.py::test_example -n 0 -s
