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
   "id": "5b2a9970",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "5b7c06d1",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository",
   "outputs": []
  },
  {
   "id": "ff1886d6",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def lookup_order(repo: ApparelRepository, order_id: str, email: str) -> dict:\n    return repo.lookup_order(order_id=order_id, email=email)",
   "outputs": []
  },
  {
   "id": "60e7f866",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def order_lookup(repo: ApparelRepository, order_id: str) -> dict:\n    return repo.order_lookup(order_id=order_id)",
   "outputs": []
  },
  {
   "id": "a70d57f0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def get_customer(repo: ApparelRepository, customer_id: str) -> dict:\n    return repo.get_customer(customer_id=customer_id)",
   "outputs": []
  },
  {
   "id": "ffb62bf9",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def process_refund(\n    repo: ApparelRepository, order_id: str, amount: float, reason: str\n) -> dict:\n    return repo.process_refund(order_id=order_id, amount=amount, reason=reason)",
   "outputs": []
  },
  {
   "id": "e44c03dd",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def get_order_tracking(repo: ApparelRepository, order_id: str) -> dict:\n    return repo.get_order_tracking(order_id=order_id)",
   "outputs": []
  },
  {
   "id": "a953f519",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def check_return_policy(repo: ApparelRepository, order_id: str, product_id: str) -> dict:\n    return repo.check_return_policy(order_id=order_id, product_id=product_id)",
   "outputs": []
  },
  {
   "id": "f5384e89",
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
