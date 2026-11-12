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
   "id": "f5cd999e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "6ae23e45",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from copy import deepcopy\nfrom dataclasses import dataclass, field",
   "outputs": []
  },
  {
   "id": "59d1eb4f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.seed_data import COUPONS, INVENTORY, ORDERS, PRODUCTS",
   "outputs": []
  },
  {
   "id": "f18ac3f0",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "@dataclass\nclass StoreState:\n    products: list[dict] = field(default_factory=lambda: deepcopy(PRODUCTS))\n    inventory: list[dict] = field(default_factory=lambda: deepcopy(INVENTORY))\n    orders: list[dict] = field(default_factory=lambda: deepcopy(ORDERS))\n    coupons: dict[str, float] = field(default_factory=lambda: deepcopy(COUPONS))\n    reservations: list[dict] = field(default_factory=list)\n    carts: dict[str, dict] = field(default_factory=dict)\n    exchange_requests: list[dict] = field(default_factory=list)\n    next_cart_number: int = 1\n    next_exchange_number: int = 1",
   "outputs": []
  }
 ]
}
