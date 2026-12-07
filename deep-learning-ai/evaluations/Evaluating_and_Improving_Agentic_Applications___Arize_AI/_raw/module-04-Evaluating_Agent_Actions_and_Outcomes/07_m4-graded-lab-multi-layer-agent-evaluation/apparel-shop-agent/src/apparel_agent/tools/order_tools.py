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
   "id": "481d111d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "1fdb8586",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository",
   "outputs": []
  },
  {
   "id": "00aa43b3",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def lookup_order(repo: ApparelRepository, order_id: str, email: str) -> dict:\n    return repo.lookup_order(order_id=order_id, email=email)",
   "outputs": []
  },
  {
   "id": "148fe1ec",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def order_lookup(repo: ApparelRepository, order_id: str) -> dict:\n    return repo.order_lookup(order_id=order_id)",
   "outputs": []
  },
  {
   "id": "41a8f07a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def get_customer(repo: ApparelRepository, customer_id: str) -> dict:\n    return repo.get_customer(customer_id=customer_id)",
   "outputs": []
  },
  {
   "id": "7b07f691",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def process_refund(\n    repo: ApparelRepository, order_id: str, amount: float, reason: str\n) -> dict:\n    return repo.process_refund(order_id=order_id, amount=amount, reason=reason)",
   "outputs": []
  },
  {
   "id": "f6004a55",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def get_order_tracking(repo: ApparelRepository, order_id: str) -> dict:\n    return repo.get_order_tracking(order_id=order_id)",
   "outputs": []
  },
  {
   "id": "5d3e2a4a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def check_return_policy(repo: ApparelRepository, order_id: str, product_id: str) -> dict:\n    return repo.check_return_policy(order_id=order_id, product_id=product_id)",
   "outputs": []
  },
  {
   "id": "f8a3ce31",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def create_exchange_request(\n    repo: ApparelRepository, order_id: str, product_id: str, new_size: str\n) -> dict:\n    return repo.create_exchange_request(\n        order_id=order_id, product_id=product_id, new_size=new_size\n    )",
   "outputs": []
  }
 ]
}
