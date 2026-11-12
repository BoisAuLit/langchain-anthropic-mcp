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
   "id": "f1969b55",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "a7ec07ba",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from typing import Any",
   "outputs": []
  },
  {
   "id": "134337bb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "JsonDict = dict[str, Any]",
   "outputs": []
  },
  {
   "id": "18e376f1",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def success_response(**kwargs: Any) -> JsonDict:\n    return {\"success\": True, **kwargs}",
   "outputs": []
  },
  {
   "id": "bbaa2e6d",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def failure_response(reason: str, **kwargs: Any) -> JsonDict:\n    return {\"success\": False, \"reason\": reason, **kwargs}",
   "outputs": []
  }
 ]
}
