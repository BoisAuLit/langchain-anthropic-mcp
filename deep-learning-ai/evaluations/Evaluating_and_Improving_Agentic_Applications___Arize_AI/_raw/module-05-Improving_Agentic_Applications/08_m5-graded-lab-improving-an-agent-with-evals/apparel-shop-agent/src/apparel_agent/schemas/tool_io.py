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
   "id": "d582431f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "55ee6dc0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from typing import Any",
   "outputs": []
  },
  {
   "id": "ba6b31fe",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "JsonDict = dict[str, Any]",
   "outputs": []
  },
  {
   "id": "d08f8629",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def success_response(**kwargs: Any) -> JsonDict:\n    return {\"success\": True, **kwargs}",
   "outputs": []
  },
  {
   "id": "6562d4c8",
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
