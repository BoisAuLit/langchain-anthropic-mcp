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
   "id": "3b29ea58",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "8d1b9cf9",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.schemas.domain import AgentResult",
   "outputs": []
  },
  {
   "id": "5933b483",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "class BaseAgent:\n    def run(self, message: str, scenario_name: str | None = None) -> AgentResult:\n        raise NotImplementedError",
   "outputs": []
  }
 ]
}
