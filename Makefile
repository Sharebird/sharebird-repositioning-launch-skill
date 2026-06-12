PLUGIN_NAME := sharebird-repositioning-launch
SKILL_DIR := skills/$(PLUGIN_NAME)
TEMPLATE := $(SKILL_DIR)/templates/repositioning-launch.xlsx
FILL := $(SKILL_DIR)/scripts/fill_launch.py
VERSION := $(shell python3 -c "import json; print(json.load(open('.claude-plugin/plugin.json'))['version'])")
DIST_DIR := dist
ARTIFACT := $(DIST_DIR)/$(PLUGIN_NAME)-v$(VERSION).zip

.PHONY: help validate plugin install clean smoke ingest-smoke smoke-all

help:
	@echo "Targets:"
	@echo "  make validate      Validate plugin.json + skill files exist"
	@echo "  make plugin        Build $(ARTIFACT)"
	@echo "  make install       Symlink the skill into ~/.claude/skills/ for local use"
	@echo "  make smoke         Run fill_launch.py with a sample payload"
	@echo "  make ingest-smoke  Run ingest_inputs.py against fixture files"
	@echo "  make smoke-all     Run both smoke tests"
	@echo "  make clean         Remove dist/"

validate:
	@python3 -c "import json; json.load(open('.claude-plugin/plugin.json')); print('plugin.json OK')"
	@test -f $(SKILL_DIR)/SKILL.md && echo "SKILL.md OK" || (echo "MISSING $(SKILL_DIR)/SKILL.md"; exit 1)
	@test -f $(TEMPLATE) && echo "template OK" || (echo "MISSING $(TEMPLATE)"; exit 1)
	@test -f $(SKILL_DIR)/references/rubric.md && echo "rubric.md OK" || (echo "MISSING rubric"; exit 1)
	@test -f $(FILL) && echo "fill script OK" || (echo "MISSING $(FILL)"; exit 1)

plugin: validate
	@mkdir -p $(DIST_DIR)
	@rm -f $(ARTIFACT)
	@zip -r $(ARTIFACT) .claude-plugin skills LICENSE README.md CHANGELOG.md \
		-x "*.DS_Store" -x "*__pycache__*" -x "*.pyc" -x "dist/*" >/dev/null
	@echo "Built $(ARTIFACT)"

install:
	@mkdir -p $$HOME/.claude/skills
	@ln -snf "$$(pwd)/$(SKILL_DIR)" $$HOME/.claude/skills/$(PLUGIN_NAME)
	@echo "Linked $$HOME/.claude/skills/$(PLUGIN_NAME) -> $$(pwd)/$(SKILL_DIR)"

smoke:
	@python3 scripts/smoke_fill_launch.py

ingest-smoke:
	@python3 scripts/smoke_ingest_inputs.py

smoke-all: smoke ingest-smoke

clean:
	rm -rf $(DIST_DIR)
