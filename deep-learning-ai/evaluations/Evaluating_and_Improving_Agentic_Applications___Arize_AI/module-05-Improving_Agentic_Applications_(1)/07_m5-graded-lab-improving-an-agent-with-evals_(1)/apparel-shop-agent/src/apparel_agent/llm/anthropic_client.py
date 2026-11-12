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
   "id": "598dff4a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "9446ea0a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import os\nfrom typing import Any",
   "outputs": []
  },
  {
   "id": "b64750bd",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "class AnthropicMessagesClient:\n    def __init__(self, api_key: str | None = None) -> None:\n        try:\n            from anthropic import Anthropic\n        except ImportError as exc:\n            raise RuntimeError(\"Install anthropic to use LLMAgent.\") from exc\n        self.client = Anthropic(api_key=api_key or os.getenv(\"ANTHROPIC_API_KEY\"))\n\n    def create_message(self, **kwargs: Any) -> Any:\n        return self.client.messages.create(**kwargs)",
   "outputs": []
  }
 ]
}
