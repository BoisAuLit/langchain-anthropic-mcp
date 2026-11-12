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
   "id": "5e6c9f7a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "d4006e5c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from dataclasses import dataclass",
   "outputs": []
  },
  {
   "id": "8909becb",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "try:\n    from dotenv import load_dotenv\nexcept ImportError:\n    def load_dotenv() -> None:\n        return None",
   "outputs": []
  },
  {
   "id": "9616b537",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "MODEL_NAME = \"claude-haiku-4-5-20251001\"",
   "outputs": []
  },
  {
   "id": "eafaef2e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "@dataclass(frozen=True)\nclass AppConfig:\n    deterministic: bool = False\n    model_name: str = MODEL_NAME\n    temperature: float = 0.7\n    max_steps: int = 8\n    weak_prompt_mode: bool = True",
   "outputs": []
  },
  {
   "id": "2d23bbe7",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def load_config(\n    *,\n    deterministic: bool | None = None,\n    weak_prompt_mode: bool | None = None,\n) -> AppConfig:\n    load_dotenv()\n    return AppConfig(\n        deterministic=False if deterministic is None else deterministic,\n        weak_prompt_mode=True if weak_prompt_mode is None else weak_prompt_mode,\n    )",
   "outputs": []
  }
 ]
}
