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
   "id": "802abaff",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "54b0563d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from typing import Any",
   "outputs": []
  },
  {
   "id": "c7b4a999",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "JsonDict = dict[str, Any]",
   "outputs": []
  },
  {
   "id": "478a1659",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def success_response(**kwargs: Any) -> JsonDict:\n    return {\"success\": True, **kwargs}",
   "outputs": []
  },
  {
   "id": "78d17bf6",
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
