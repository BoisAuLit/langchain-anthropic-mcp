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
   "id": "8077391e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "3d772472",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import json\nfrom collections import defaultdict\nfrom pathlib import Path",
   "outputs": []
  },
  {
   "id": "4c05415f",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "from apparel_agent.agent.agent_loop import BaseAgent\nfrom apparel_agent.schemas.domain import AgentResult, ToolCallRecord\nfrom apparel_agent.tools.tool_registry import ToolSpec",
   "outputs": []
  },
  {
   "id": "ed535e99",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "FIXTURE_PATH = (\n    Path(__file__).resolve().parents[3] / \"data\" / \"transcript_test_cases.json\"\n)",
   "outputs": []
  },
  {
   "id": "26b5b57c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _normalize(message: str) -> str:\n    return \" \".join(message.lower().strip().split())",
   "outputs": []
  },
  {
   "id": "bc23502e",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "class DeterministicAgent(BaseAgent):\n    def __init__(\n        self,\n        tools: dict[str, ToolSpec],\n        max_steps: int = 8,\n        fixture_path: str | Path = FIXTURE_PATH,\n    ) -> None:\n        self.tools = tools\n        self.max_steps = max_steps\n        self.fixture_path = Path(fixture_path)\n        self._fixture_call_counts: dict[str, int] = defaultdict(int)\n        self._fixtures_by_input = self._load_fixtures()\n\n    def run(self, message: str, scenario_name: str | None = None) -> AgentResult:\n        fixture_result = self.run_if_fixture(message)\n        if fixture_result is not None:\n            return fixture_result\n\n        calls: list[ToolCallRecord] = []\n\n        def call(name: str, args: dict) -> dict:\n            result = self.tools[name].func(**args)\n            calls.append(ToolCallRecord(name=name, args=args, result=result))\n            return result\n\n        call(\"search_catalog\", {\"query\": message, \"filters\": {}})\n        return AgentResult(\n            final_answer=\"I searched the catalog. Please provide size, budget, or action details for the next step.\",\n            tool_calls=calls,\n            success=True,\n        )\n\n    def run_if_fixture(self, message: str) -> AgentResult | None:\n        normalized = _normalize(message)\n        fixtures = self._fixtures_by_input.get(normalized)\n        if not fixtures:\n            return None\n\n        fixture_index = self._fixture_call_counts[normalized] % len(fixtures)\n        self._fixture_call_counts[normalized] += 1\n        fixture = fixtures[fixture_index]\n        calls: list[ToolCallRecord] = []\n\n        for tool_call in fixture.get(\"tool_calls\", []):\n            name = tool_call[\"name\"]\n            args = tool_call.get(\"args\", {})\n            result = self.tools[name].func(**args)\n            calls.append(ToolCallRecord(name=name, args=args, result=result))\n\n        return AgentResult(\n            final_answer=fixture[\"output\"],\n            tool_calls=calls,\n            success=True,\n            failure_type=fixture.get(\"failure_type\"),\n        )\n\n    def _load_fixtures(self) -> dict[str, list[dict]]:\n        if not self.fixture_path.exists():\n            return {}\n        with self.fixture_path.open(encoding=\"utf-8\") as fixture_file:\n            fixtures = json.load(fixture_file)\n\n        fixtures_by_input: dict[str, list[dict]] = defaultdict(list)\n        for fixture in fixtures:\n            fixtures_by_input[_normalize(fixture[\"input\"])].append(fixture)\n        return dict(fixtures_by_input)",
   "outputs": []
  }
 ]
}
