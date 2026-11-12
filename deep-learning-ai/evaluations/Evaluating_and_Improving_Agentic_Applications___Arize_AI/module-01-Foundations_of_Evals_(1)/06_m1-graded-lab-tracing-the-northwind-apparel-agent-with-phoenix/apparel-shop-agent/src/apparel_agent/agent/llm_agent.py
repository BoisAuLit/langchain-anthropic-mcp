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
   "id": "4a524db5",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "12712464",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import json\nfrom typing import Any",
   "outputs": []
  },
  {
   "id": "dae5bc1b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.agent.agent_loop import BaseAgent\nfrom apparel_agent.agent.deterministic_agent import DeterministicAgent\nfrom apparel_agent.agent.prompts import system_prompt\nfrom apparel_agent.config import MODEL_NAME\nfrom apparel_agent.llm.anthropic_client import AnthropicMessagesClient\nfrom apparel_agent.schemas.domain import AgentResult, ToolCallRecord\nfrom apparel_agent.tools.tool_registry import ToolSpec",
   "outputs": []
  },
  {
   "id": "f6930c82",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "class LLMAgent(BaseAgent):\n    def __init__(\n        self,\n        tools: dict[str, ToolSpec],\n        *,\n        model_name: str = MODEL_NAME,\n        temperature: float = 0.7,\n        max_steps: int = 8,\n        weak_prompt_mode: bool = True,\n        system_prompt: str | None = None,\n        client: AnthropicMessagesClient | None = None,\n    ) -> None:\n        self.tools = tools\n        self.model_name = model_name\n        self.temperature = temperature\n        self.max_steps = max_steps\n        self.weak_prompt_mode = weak_prompt_mode\n        # Optional override for the system prompt. When None, the prompt is derived\n        # from weak_prompt_mode via prompts.system_prompt().\n        self.custom_system_prompt = system_prompt\n        self.client = client or AnthropicMessagesClient()\n        self.fixture_agent = DeterministicAgent(tools, max_steps=max_steps)\n\n    def run(self, message: str, scenario_name: str | None = None) -> AgentResult:\n        fixture_result = self.fixture_agent.run_if_fixture(message)\n        if fixture_result is not None:\n            return fixture_result\n\n        messages: list[dict[str, Any]] = [{\"role\": \"user\", \"content\": message}]\n        tool_calls: list[ToolCallRecord] = []\n\n        for _ in range(self.max_steps):\n            response = self.client.create_message(\n                model=self.model_name,\n                max_tokens=800,\n                temperature=self.temperature,\n                system=self.custom_system_prompt or system_prompt(self.weak_prompt_mode),\n                messages=messages,\n                tools=[spec.anthropic_schema() for spec in self.tools.values()],\n            )\n            messages.append(\n                {\"role\": \"assistant\", \"content\": [self._content_block_to_dict(block) for block in response.content]}\n            )\n\n            tool_results = []\n            final_parts = []\n            for block in response.content:\n                block_type = getattr(block, \"type\", None)\n                if block_type == \"text\":\n                    text = getattr(block, \"text\", \"\")\n                    if text:\n                        final_parts.append(text)\n                elif block_type == \"tool_use\":\n                    name = getattr(block, \"name\")\n                    args = dict(getattr(block, \"input\", {}) or {})\n                    tool_use_id = getattr(block, \"id\")\n                    result = self._execute_tool(name, args, scenario_name)\n                    tool_calls.append(ToolCallRecord(name=name, args=args, result=result))\n                    tool_results.append(\n                        {\n                            \"type\": \"tool_result\",\n                            \"tool_use_id\": tool_use_id,\n                            \"content\": _compact_json(result),\n                        }\n                    )\n\n            if tool_results:\n                messages.append({\"role\": \"user\", \"content\": tool_results})\n                continue\n\n            final_answer = \"\\n\".join(final_parts).strip()\n            return AgentResult(final_answer=final_answer, tool_calls=tool_calls, success=True)\n\n        return AgentResult(\n            final_answer=\"I could not complete the request within the tool-step limit.\",\n            tool_calls=tool_calls,\n            success=False,\n            failure_type=\"max_steps_exceeded\",\n        )\n\n    def _execute_tool(self, name: str, args: dict, scenario_name: str | None) -> dict:\n        if name not in self.tools:\n            return {\"success\": False, \"reason\": \"unknown_tool\", \"tool_name\": name}\n        try:\n            return self.tools[name].func(**args)\n        except Exception as exc:\n            return {\"success\": False, \"reason\": \"tool_exception\", \"error\": str(exc)}\n\n    def _content_block_to_dict(self, block: Any) -> dict:\n        if hasattr(block, \"model_dump\"):\n            return block.model_dump()\n        if getattr(block, \"type\", None) == \"text\":\n            return {\"type\": \"text\", \"text\": getattr(block, \"text\", \"\")}\n        if getattr(block, \"type\", None) == \"tool_use\":\n            return {\n                \"type\": \"tool_use\",\n                \"id\": getattr(block, \"id\"),\n                \"name\": getattr(block, \"name\"),\n                \"input\": getattr(block, \"input\", {}) or {},\n            }\n        return {\"type\": \"text\", \"text\": str(block)}",
   "outputs": []
  },
  {
   "id": "3a076217",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def _compact_json(value: Any) -> str:\n    return json.dumps(value, sort_keys=True, separators=(\",\", \":\"))",
   "outputs": []
  }
 ]
}
