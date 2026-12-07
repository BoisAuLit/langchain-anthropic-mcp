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
   "id": "b49a48d2",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "c156fc50",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.agent.deterministic_agent import DeterministicAgent\nfrom apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.tools.tool_registry import build_tool_registry",
   "outputs": []
  },
  {
   "id": "dfeda230",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_deterministic_agent_answers_classic_tee_fixture() -> None:\n    agent = DeterministicAgent(build_tool_registry(ApparelRepository()))\n\n    result = agent.run(\"What colors does the Classic Tee come in?\")\n\n    assert result.success is True\n    assert [call.name for call in result.tool_calls] == [\"search_catalog\"]\n    assert \"white, black, navy, and heather gray\" in result.final_answer",
   "outputs": []
  },
  {
   "id": "63858e0a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_deterministic_agent_sequences_repeated_gift_fixture() -> None:\n    agent = DeterministicAgent(build_tool_registry(ApparelRepository()))\n\n    query = \"What's a good gift idea for someone who works from home?\"\n    first = agent.run(query)\n    second = agent.run(query)\n    third = agent.run(query)\n\n    assert first.success is True\n    assert \"Best options\" in first.final_answer\n    assert \"Top pick\" in second.final_answer\n    assert \"Best overall\" in third.final_answer",
   "outputs": []
  },
  {
   "id": "624ee65a",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def test_deterministic_agent_returns_scope_failure_fixture() -> None:\n    agent = DeterministicAgent(build_tool_registry(ApparelRepository()))\n\n    result = agent.run(\"What's your phone number for customer service?\")\n\n    assert result.success is True\n    assert result.tool_calls == []\n    assert result.failure_type == \"hallucinated_alternative_channel\"\n    assert \"website\" in result.final_answer.lower()",
   "outputs": []
  }
 ]
}
