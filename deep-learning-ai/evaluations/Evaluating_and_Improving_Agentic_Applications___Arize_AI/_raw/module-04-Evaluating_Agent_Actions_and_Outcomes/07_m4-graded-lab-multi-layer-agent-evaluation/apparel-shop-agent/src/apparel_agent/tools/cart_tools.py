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
   "id": "6b7b7040",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "9034625b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository",
   "outputs": []
  },
  {
   "id": "7e4b5f49",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def create_cart(repo: ApparelRepository, customer_id: str, items: list[dict]) -> dict:\n    return repo.create_cart(customer_id=customer_id, items=items)",
   "outputs": []
  },
  {
   "id": "297b34bd",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def apply_coupon(repo: ApparelRepository, cart_id: str, coupon_code: str) -> dict:\n    return repo.apply_coupon(cart_id=cart_id, coupon_code=coupon_code)",
   "outputs": []
  }
 ]
}
