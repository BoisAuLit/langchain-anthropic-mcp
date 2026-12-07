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
   "id": "bf0c9d9c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "4ae1eac8",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.observability.evals import evaluate_tool_fidelity\nfrom apparel_agent.schemas.domain import ToolCallRecord",
   "outputs": []
  },
  {
   "id": "9fca7fe0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_tool_fidelity_passes_matching_tools() -> None:\n    calls = [\n        ToolCallRecord(name=\"search_catalog\", args={}, result={}),\n        ToolCallRecord(name=\"check_inventory\", args={}, result={}),\n    ]\n\n    result = evaluate_tool_fidelity([\"search_catalog\", \"check_inventory\"], calls)\n\n    assert result[\"label\"] == \"PASS\"\n    assert result[\"score\"] == 1",
   "outputs": []
  },
  {
   "id": "75a3f00a",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def test_tool_fidelity_reports_missing_and_unexpected_tools() -> None:\n    calls = [ToolCallRecord(name=\"search_catalog\", args={}, result={})]\n\n    result = evaluate_tool_fidelity([\"lookup_order\"], calls)\n\n    assert result[\"label\"] == \"FAIL\"\n    assert result[\"missing_tools\"] == [\"lookup_order\"]\n    assert result[\"unexpected_tools\"] == [\"search_catalog\"]",
   "outputs": []
  }
 ]
}
