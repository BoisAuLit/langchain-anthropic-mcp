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
   "id": "f40e53cc",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "d5f5b2dd",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "try:\n    from pydantic import BaseModel\nexcept ImportError:\n    class BaseModel:\n        def __init__(self, **data):\n            for key, value in data.items():\n                setattr(self, key, value)",
   "outputs": []
  },
  {
   "id": "8b769a6c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class Product(BaseModel):\n    id: str\n    name: str\n    category: str\n    color: str\n    colors: list[str]\n    fabric: str\n    description: str\n    sizes: list[str]\n    price: float\n    available: bool\n    returnable: bool\n    final_sale: bool\n    care: str",
   "outputs": []
  },
  {
   "id": "46428836",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class InventoryItem(BaseModel):\n    product_id: str\n    size: str\n    store_id: str\n    quantity: int",
   "outputs": []
  },
  {
   "id": "0c1082de",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class OrderLine(BaseModel):\n    product_id: str\n    size: str\n    delivered_days_ago: int",
   "outputs": []
  },
  {
   "id": "c5213a79",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class Order(BaseModel):\n    order_id: str\n    email: str\n    customer_id: str\n    status: str\n    tracking_number: str\n    carrier: str\n    placed_at: str\n    estimated_delivery: str | None\n    items: list[OrderLine]",
   "outputs": []
  },
  {
   "id": "b5e95d24",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class ToolCallRecord(BaseModel):\n    name: str\n    args: dict\n    result: dict",
   "outputs": []
  },
  {
   "id": "5d67dfdc",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class AgentResult(BaseModel):\n    final_answer: str\n    tool_calls: list[ToolCallRecord]\n    success: bool\n    failure_type: str | None = None",
   "outputs": []
  }
 ]
}
