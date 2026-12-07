{
 "nbformat": 4,
 "nbformat_minor": 5,
 "metadata": {
  "jupytext": {
   "main_language": "bash",
   "notebook_metadata_filter": "-all",
   "cell_metadata_filter": "-all",
   "text_representation": {
    "extension": ".md",
    "format_name": "markdown"
   }
  }
 },
 "cells": [
  {
   "id": "a6218386",
   "cell_type": "markdown",
   "source": "# Northwind Apparel agent\n\n`apparel-shop-agent` is an educational, database-backed support agent for Northwind Apparel. It models a 20-product clothing catalog where an assistant can search products, check inventory, reserve items, create carts, apply coupons, look up existing orders, read shipment tracking, check return policy, and create exchange requests.\n\n## Architecture\n\n```text\nCLI or notebook\n  |\n  v\nAgent factory\n  |-----------------------------|\n  v                             v\nDeterministicAgent          LLMAgent + Anthropic Messages API\n  |                             |\n  |                             v\n  |                         Tool loop\n  |                             |\n  v                             v\nTool registry ------------> Python tools\n                                |\n                                v\n                         ApparelRepository\n                                |\n                                v\n                         SQLite database\n```\n\nThe repository seeds SQL tables for the Northwind Apparel catalog, product sizes, inventory, orders, order items, tracking events, coupons, reservations, carts, and exchange requests. SQLite is used for the lab runtime because it needs no external service, while the schema and repository boundary mirror the same pattern you would use with MySQL.\n\nExact transcript test prompts are also stored in `data/transcript_test_cases.json`. `LLMAgent` checks that file before making a model call: matching prompts return deterministic fixture outputs, while all other prompts call Claude normally.\n\n## Setup",
   "metadata": {}
  },
  {
   "id": "2d80ee42",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "python -m venv .venv\nsource .venv/bin/activate\npip install -e \".[dev]\"",
   "outputs": []
  },
  {
   "id": "dcfcae0a",
   "cell_type": "markdown",
   "source": "`ANTHROPIC_API_KEY` is required only for LLM mode. Scripted deterministic mode and tests do not perform network calls.\n\n## Run The Demo\n\nScripted deterministic mode:",
   "metadata": {}
  },
  {
   "id": "7594eef6",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "python -m apparel_agent.main --deterministic",
   "outputs": []
  },
  {
   "id": "b557abba",
   "cell_type": "markdown",
   "source": "LLM mode:",
   "metadata": {}
  },
  {
   "id": "553ca560",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "export ANTHROPIC_API_KEY=\"...\"\npython -m apparel_agent.main",
   "outputs": []
  },
  {
   "id": "e9a40fb5",
   "cell_type": "markdown",
   "source": "Run one custom prompt:",
   "metadata": {}
  },
  {
   "id": "ba6cb650",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "python -m apparel_agent.main --prompt \"Where is order ORD-1002?\"",
   "outputs": []
  },
  {
   "id": "6154e6ee",
   "cell_type": "markdown",
   "source": "## Tests",
   "metadata": {}
  },
  {
   "id": "41feb86f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "pytest",
   "outputs": []
  },
  {
   "id": "e32fb337",
   "cell_type": "markdown",
   "source": "## Package Layout\n\n```text\nsrc/apparel_agent/\n  config.py\n  main.py\n  data/\n  tools/\n  agent/\n  llm/\n  observability/\n  scenarios/\n  schemas/\ntests/\n```\n",
   "metadata": {}
  }
 ]
}
