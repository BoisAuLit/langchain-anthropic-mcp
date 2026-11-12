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
   "id": "17e0f192",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "66bb8d90",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from dataclasses import dataclass",
   "outputs": []
  },
  {
   "id": "98b98e9e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "try:\n    from dotenv import load_dotenv\nexcept ImportError:\n    def load_dotenv() -> None:\n        return None",
   "outputs": []
  },
  {
   "id": "430f7149",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "MODEL_NAME = \"claude-haiku-4-5-20251001\"",
   "outputs": []
  },
  {
   "id": "9649d7c0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "@dataclass(frozen=True)\nclass AppConfig:\n    deterministic: bool = False\n    model_name: str = MODEL_NAME\n    temperature: float = 0.7\n    max_steps: int = 8\n    weak_prompt_mode: bool = True",
   "outputs": []
  },
  {
   "id": "2e0e92c8",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def load_config(\n    *,\n    deterministic: bool | None = None,\n    weak_prompt_mode: bool | None = None,\n) -> AppConfig:\n    load_dotenv()\n    return AppConfig(\n        deterministic=False if deterministic is None else deterministic,\n        weak_prompt_mode=True if weak_prompt_mode is None else weak_prompt_mode,\n    )",
   "outputs": []
  }
 ]
}
