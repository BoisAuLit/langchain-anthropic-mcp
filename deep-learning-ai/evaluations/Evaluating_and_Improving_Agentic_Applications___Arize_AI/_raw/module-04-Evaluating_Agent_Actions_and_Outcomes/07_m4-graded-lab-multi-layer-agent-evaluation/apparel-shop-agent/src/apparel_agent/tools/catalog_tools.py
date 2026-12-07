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
   "id": "ddf1fa65",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "b6e1c40d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository",
   "outputs": []
  },
  {
   "id": "303b71b8",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def search_catalog(repo: ApparelRepository, query: str, filters: dict | None = None) -> dict:\n    return repo.search_catalog(query=query, filters=filters)",
   "outputs": []
  },
  {
   "id": "dba15712",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def get_product_details(repo: ApparelRepository, product_id: str) -> dict:\n    return repo.get_product_details(product_id=product_id)",
   "outputs": []
  }
 ]
}
