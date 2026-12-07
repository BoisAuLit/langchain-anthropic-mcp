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
   "id": "1690b543",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "bc7a2b46",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from typing import Any",
   "outputs": []
  },
  {
   "id": "50e018fb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "JsonDict = dict[str, Any]",
   "outputs": []
  },
  {
   "id": "e4d33d31",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def success_response(**kwargs: Any) -> JsonDict:\n    return {\"success\": True, **kwargs}",
   "outputs": []
  },
  {
   "id": "323450db",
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
