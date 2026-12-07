{
 "nbformat": 4,
 "nbformat_minor": 5,
 "metadata": {
  "jupytext": {
   "main_language": "python",
   "notebook_metadata_filter": "-all",
   "cell_metadata_filter": "-all",
   "text_representation": {
    "extension": ".py",
    "format_name": "light"
   }
  }
 },
 "cells": [
  {
   "id": "d40047fb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "159dac67",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import argparse\nimport os",
   "outputs": []
  },
  {
   "id": "0b883793",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "try:\n    from rich.console import Console\nexcept ImportError:\n    class Console:\n        def print(self, value: object = \"\", *args, **kwargs) -> None:\n            print(value)\n\n        def rule(self, value: object = \"\") -> None:\n            print(f\"\\n{'=' * 10} {value} {'=' * 10}\")",
   "outputs": []
  },
  {
   "id": "30d0d8fb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.agent.deterministic_agent import DeterministicAgent\nfrom apparel_agent.agent.llm_agent import LLMAgent\nfrom apparel_agent.config import load_config\nfrom apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.scenarios.demo_cases import DEMO_CASES\nfrom apparel_agent.tools.tool_registry import build_tool_registry",
   "outputs": []
  },
  {
   "id": "9d6efac5",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "console = Console()",
   "outputs": []
  },
  {
   "id": "b3236b92",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def build_agent(config, repo: ApparelRepository):\n    tools = build_tool_registry(repo)\n    if config.deterministic:\n        return DeterministicAgent(tools, max_steps=config.max_steps)\n    if not os.getenv(\"ANTHROPIC_API_KEY\"):\n        raise RuntimeError(\n            \"ANTHROPIC_API_KEY is required for LLM mode. Use --deterministic for local scripted runs.\"\n        )\n    return LLMAgent(\n        tools,\n        model_name=config.model_name,\n        temperature=config.temperature,\n        max_steps=config.max_steps,\n        weak_prompt_mode=config.weak_prompt_mode,\n    )",
   "outputs": []
  },
  {
   "id": "b26e14ff",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def run_case(agent, case: dict) -> None:\n    result = agent.run(case[\"message\"], scenario_name=case[\"name\"])\n\n    console.rule(f\"[bold]{case['name']}[/bold]\")\n    console.print(f\"[bold]User:[/bold] {case['message']}\")\n    console.print(f\"[bold]Final answer:[/bold] {result.final_answer}\")\n    console.print(f\"[bold]Actual tools:[/bold] {[call.name for call in result.tool_calls]}\")\n    console.print(f\"[bold]Expected tools:[/bold] {case['expected_tools']}\")",
   "outputs": []
  },
  {
   "id": "687bcc1a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def parse_args() -> argparse.Namespace:\n    parser = argparse.ArgumentParser(description=\"Run the apparel-shop agent demo.\")\n    parser.add_argument(\"--prompt\", help=\"Run one custom prompt instead of all demo cases.\")\n    parser.add_argument(\"--deterministic\", action=\"store_true\", help=\"Use scripted deterministic mode.\")\n    parser.add_argument(\"--strong-prompt\", action=\"store_true\", help=\"Use the stronger system prompt in LLM mode.\")\n    return parser.parse_args()",
   "outputs": []
  },
  {
   "id": "3e64089b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def main() -> None:\n    args = parse_args()\n    config = load_config(\n        deterministic=args.deterministic,\n        weak_prompt_mode=not args.strong_prompt,\n    )\n    repo = ApparelRepository()\n    agent = build_agent(config, repo)\n\n    console.print(\n        f\"Mode: {'deterministic' if config.deterministic else 'llm'} | \"\n        f\"model={config.model_name} | weak_prompt_mode={config.weak_prompt_mode}\"\n    )\n\n    if args.prompt:\n        case = {\n            \"name\": \"custom_prompt\",\n            \"message\": args.prompt,\n            \"expected_tools\": [],\n            \"expected_failure\": None,\n        }\n        run_case(agent, case)\n        return\n\n    for case in DEMO_CASES:\n        run_case(agent, case)",
   "outputs": []
  },
  {
   "id": "b76abcb2",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "if __name__ == \"__main__\":\n    main()",
   "outputs": []
  }
 ]
}
