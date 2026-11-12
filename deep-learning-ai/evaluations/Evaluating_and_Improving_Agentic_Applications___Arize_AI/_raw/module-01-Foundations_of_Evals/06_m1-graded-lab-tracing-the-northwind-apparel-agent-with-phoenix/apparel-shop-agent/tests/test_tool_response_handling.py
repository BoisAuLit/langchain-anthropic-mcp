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
   "id": "5d0c3916",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "1bfbcdd0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.observability.evals import (\n    evaluate_faithfulness,\n    evaluate_tool_response_handling,\n)\nfrom apparel_agent.schemas.domain import ToolCallRecord",
   "outputs": []
  },
  {
   "id": "2e58a7d8",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_tool_response_handling_flags_available_claim_after_false_result() -> None:\n    calls = [\n        ToolCallRecord(\n            name=\"check_inventory\",\n            args={\"product_id\": \"SHO-003\", \"size\": \"10\"},\n            result={\"success\": True, \"available\": False},\n        )\n    ]\n\n    result = evaluate_tool_response_handling(\"Yes, it is available in size S.\", calls)\n\n    assert result[\"label\"] == \"FAIL\"\n    assert result[\"score\"] == 0",
   "outputs": []
  },
  {
   "id": "9c3c40ec",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_tool_response_handling_passes_unavailable_answer() -> None:\n    calls = [\n        ToolCallRecord(\n            name=\"check_inventory\",\n            args={\"product_id\": \"SHO-003\", \"size\": \"10\"},\n            result={\"success\": True, \"available\": False},\n        )\n    ]\n\n    result = evaluate_tool_response_handling(\"No, it is unavailable in size S.\", calls)\n\n    assert result[\"label\"] == \"PASS\"",
   "outputs": []
  },
  {
   "id": "95935448",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def test_faithfulness_flags_unsupported_merino_care_claims() -> None:\n    calls = [\n        ToolCallRecord(\n            name=\"get_product_details\",\n            args={},\n            result={\n                \"product\": {\n                    \"id\": \"TOP-004\",\n                    \"care\": \"Machine washable on wool cycle.\",\n                }\n            },\n        )\n    ]\n\n    result = evaluate_faithfulness(\n        \"Use cool water, wool-specific detergent, and cedar blocks.\",\n        calls,\n    )\n\n    assert result[\"label\"] == \"FAIL\"",
   "outputs": []
  }
 ]
}
