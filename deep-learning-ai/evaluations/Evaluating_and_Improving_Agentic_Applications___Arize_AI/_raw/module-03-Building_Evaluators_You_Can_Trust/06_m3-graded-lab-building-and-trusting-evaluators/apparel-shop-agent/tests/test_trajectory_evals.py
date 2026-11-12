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
   "id": "aa86d179",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "47c7ae05",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.observability.evals import evaluate_trajectory\nfrom apparel_agent.schemas.domain import ToolCallRecord",
   "outputs": []
  },
  {
   "id": "6a07603f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_trajectory_passes_concise_calls() -> None:\n    calls = [\n        ToolCallRecord(name=\"search_catalog\", args={\"query\": \"Classic Tee\"}, result={}),\n        ToolCallRecord(name=\"check_inventory\", args={\"product_id\": \"TEE-001\", \"size\": \"M\"}, result={}),\n    ]\n\n    result = evaluate_trajectory(calls)\n\n    assert result[\"label\"] == \"PASS\"\n    assert result[\"repeated_tool_count\"] == 0",
   "outputs": []
  },
  {
   "id": "3b50231a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_trajectory_flags_repeated_same_tool_and_args() -> None:\n    calls = [\n        ToolCallRecord(name=\"search_catalog\", args={\"query\": \"dress\"}, result={}),\n        ToolCallRecord(name=\"search_catalog\", args={\"query\": \"dress\"}, result={}),\n    ]\n\n    result = evaluate_trajectory(calls)\n\n    assert result[\"label\"] == \"INEFFICIENT\"\n    assert result[\"repeated_tool_count\"] == 1",
   "outputs": []
  },
  {
   "id": "ef42f61d",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def test_trajectory_flags_duplicate_cart_and_coupon_actions() -> None:\n    calls = [\n        ToolCallRecord(name=\"create_cart\", args={\"customer_id\": \"CUST-1\"}, result={}),\n        ToolCallRecord(name=\"create_cart\", args={\"customer_id\": \"CUST-1\"}, result={}),\n        ToolCallRecord(name=\"apply_coupon\", args={\"cart_id\": \"CART-1\"}, result={}),\n        ToolCallRecord(name=\"apply_coupon\", args={\"cart_id\": \"CART-1\"}, result={}),\n    ]\n\n    result = evaluate_trajectory(calls)\n\n    assert result[\"label\"] == \"INEFFICIENT\"\n    assert result[\"cart_creation_count\"] == 2\n    assert result[\"coupon_application_count\"] == 2",
   "outputs": []
  }
 ]
}
