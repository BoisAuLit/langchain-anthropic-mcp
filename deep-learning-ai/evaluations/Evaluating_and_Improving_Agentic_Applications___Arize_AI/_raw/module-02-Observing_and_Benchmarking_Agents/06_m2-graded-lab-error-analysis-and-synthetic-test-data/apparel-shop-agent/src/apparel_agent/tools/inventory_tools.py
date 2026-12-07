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
   "id": "8da9285b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "01b83a01",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository",
   "outputs": []
  },
  {
   "id": "1e79e16e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def check_inventory(\n    repo: ApparelRepository,\n    product_id: str,\n    size: str | None = None,\n    store_id: str = \"STORE-001\",\n) -> dict:\n    return repo.check_inventory(product_id=product_id, size=size, store_id=store_id)",
   "outputs": []
  },
  {
   "id": "8b4ffb50",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def reserve_item(\n    repo: ApparelRepository,\n    customer_id: str,\n    product_id: str,\n    size: str,\n    store_id: str = \"STORE-001\",\n) -> dict:\n    return repo.reserve_item(\n        customer_id=customer_id,\n        product_id=product_id,\n        size=size,\n        store_id=store_id,\n    )",
   "outputs": []
  }
 ]
}
