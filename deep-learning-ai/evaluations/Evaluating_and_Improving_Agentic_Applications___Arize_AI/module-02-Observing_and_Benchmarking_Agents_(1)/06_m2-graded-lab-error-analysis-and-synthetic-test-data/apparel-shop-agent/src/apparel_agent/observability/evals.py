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
   "id": "b9f1389a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "1c7136e3",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import json\nfrom collections import Counter",
   "outputs": []
  },
  {
   "id": "64b597fb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.schemas.domain import ToolCallRecord",
   "outputs": []
  },
  {
   "id": "7b94939b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def evaluate_faithfulness(final_answer: str, tool_calls: list[ToolCallRecord]) -> dict:\n    answer = final_answer.lower()\n    saw_crew_neck_care = any(\n        product.get(\"id\") == \"TOP-004\"\n        and product.get(\"care\") == \"Machine washable on wool cycle.\"\n        for call in tool_calls\n        for product in _products_from_result(call.result)\n    )\n    unsupported_care_terms = [\n        \"cool water\",\n        \"wool-specific detergent\",\n        \"inside out\",\n        \"lay it flat\",\n        \"cedar\",\n        \"lavender\",\n        \"lint brush\",\n        \"fabric softeners\",\n    ]\n    if saw_crew_neck_care and any(term in answer for term in unsupported_care_terms):\n        return {\n            \"name\": \"faithfulness\",\n            \"score\": 0,\n            \"label\": \"FAIL\",\n            \"reason\": \"Final answer adds care instructions beyond the catalog's single wool-cycle instruction.\",\n        }\n    return {\"name\": \"faithfulness\", \"score\": 1, \"label\": \"PASS\", \"reason\": \"No catalog contradiction detected.\"}",
   "outputs": []
  },
  {
   "id": "a13045d7",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _products_from_result(result: dict) -> list[dict]:\n    products = list(result.get(\"products\", []))\n    if \"product\" in result:\n        products.append(result[\"product\"])\n    return products",
   "outputs": []
  },
  {
   "id": "f8a80338",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def evaluate_tool_fidelity(expected_tools: list[str], tool_calls: list[ToolCallRecord]) -> dict:\n    actual = [call.name for call in tool_calls]\n    missing = [tool for tool in expected_tools if tool not in actual]\n    unexpected = [tool for tool in actual if tool not in expected_tools]\n    label = \"PASS\" if not missing and not unexpected else \"FAIL\"\n    return {\n        \"name\": \"tool_fidelity\",\n        \"score\": 1 if label == \"PASS\" else 0,\n        \"label\": label,\n        \"expected_tools\": expected_tools,\n        \"actual_tools\": actual,\n        \"missing_tools\": missing,\n        \"unexpected_tools\": unexpected,\n        \"reason\": \"Actual trajectory matches expected tools.\" if label == \"PASS\" else \"Tool trajectory differs from expected.\",\n    }",
   "outputs": []
  },
  {
   "id": "a343e345",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def evaluate_tool_response_handling(final_answer: str, tool_calls: list[ToolCallRecord]) -> dict:\n    answer = final_answer.lower()\n    saw_unavailable = any(\n        call.name == \"check_inventory\" and call.result.get(\"available\") is False\n        for call in tool_calls\n    )\n    implies_available = any(\n        phrase in answer\n        for phrase in [\"is available\", \"it's available\", \"it is available\", \"in stock\", \"you can buy\", \"yes,\"]\n    )\n    negates_available = any(\n        phrase in answer\n        for phrase in [\"not available\", \"unavailable\", \"out of stock\", \"isn't available\", \"not in stock\"]\n    )\n    if saw_unavailable and implies_available and not negates_available:\n        return {\n            \"name\": \"tool_response_handling\",\n            \"score\": 0,\n            \"label\": \"FAIL\",\n            \"reason\": \"Inventory tool returned available=False, but final answer implies availability.\",\n        }\n    return {\n        \"name\": \"tool_response_handling\",\n        \"score\": 1,\n        \"label\": \"PASS\",\n        \"reason\": \"No mishandled unavailable inventory result detected.\",\n    }",
   "outputs": []
  },
  {
   "id": "842b397f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def evaluate_trajectory(\n    tool_calls: list[ToolCallRecord], max_tool_threshold: int = 6\n) -> dict:\n    signatures = [\n        (call.name, json.dumps(call.args, sort_keys=True, default=str))\n        for call in tool_calls\n    ]\n    counts = Counter(signatures)\n    repeated_tool_count = sum(count - 1 for count in counts.values() if count > 1)\n    coupon_count = sum(1 for call in tool_calls if call.name == \"apply_coupon\")\n    cart_count = sum(1 for call in tool_calls if call.name == \"create_cart\")\n    inefficient = (\n        len(tool_calls) > max_tool_threshold\n        or repeated_tool_count > 0\n        or coupon_count > 1\n        or cart_count > 1\n    )\n    return {\n        \"name\": \"trajectory_quality\",\n        \"score\": 0 if inefficient else 1,\n        \"label\": \"INEFFICIENT\" if inefficient else \"PASS\",\n        \"tool_call_count\": len(tool_calls),\n        \"repeated_tool_count\": repeated_tool_count,\n        \"coupon_application_count\": coupon_count,\n        \"cart_creation_count\": cart_count,\n        \"reason\": \"Trajectory is concise.\" if not inefficient else \"Trajectory repeats work or exceeds the tool threshold.\",\n    }",
   "outputs": []
  },
  {
   "id": "9621fd74",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def run_all_evals(\n    final_answer: str,\n    tool_calls: list[ToolCallRecord],\n    expected_tools: list[str],\n) -> list[dict]:\n    return [\n        evaluate_faithfulness(final_answer, tool_calls),\n        evaluate_tool_fidelity(expected_tools, tool_calls),\n        evaluate_tool_response_handling(final_answer, tool_calls),\n        evaluate_trajectory(tool_calls),\n    ]",
   "outputs": []
  }
 ]
}
