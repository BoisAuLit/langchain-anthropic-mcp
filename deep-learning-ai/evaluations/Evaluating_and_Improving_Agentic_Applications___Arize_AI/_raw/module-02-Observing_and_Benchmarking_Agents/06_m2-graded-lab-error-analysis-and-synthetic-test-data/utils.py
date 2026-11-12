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
   "id": "23377114",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import sys\nfrom pathlib import Path\nimport uuid\nimport functools\nimport json\nimport pandas as pd\nfrom IPython.display import Markdown, display, HTML\nfrom phoenix.otel import register",
   "outputs": []
  },
  {
   "id": "420bca2c",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "# register before importing claude_agent_sdk ensures that the tracking wrappers attach to the agent loop correctly\ntracer_provider = register(\n    project_name=\"dlai-ecommerce-agent\",\n    auto_instrument=True,\n    endpoint=\"http://localhost:6006/v1/traces\",\n)",
   "outputs": []
  },
  {
   "id": "99b01dcd",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "# Make the apparel shop agent package importable\nPACKAGE_ROOT = Path(\"apparel-shop-agent\").resolve()\nSRC_PATH = PACKAGE_ROOT / \"src\"\nif str(SRC_PATH) not in sys.path:\n    sys.path.insert(0, str(SRC_PATH))",
   "outputs": []
  },
  {
   "id": "06181b5e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.agent.llm_agent import LLMAgent\nfrom apparel_agent.data.database import (\n    create_seeded_connection,\n    list_table_names,\n    table_rows,\n)\nfrom apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.schemas.domain import AgentResult\nfrom apparel_agent.tools.tool_registry import ToolSpec, build_tool_registry",
   "outputs": []
  },
  {
   "id": "e53e8155",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "DB_PATH = Path(\"apparel_shop_lab.sqlite\")\nconnection = create_seeded_connection(DB_PATH, reset=True)",
   "outputs": []
  },
  {
   "id": "1d78e0c4",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "TABLE_ORDER = [\n    \"products\",\n    \"product_colors\",\n    \"product_sizes\",\n    \"inventory\",\n    \"orders\",\n    \"order_items\",\n    \"tracking_events\",\n    \"coupons\",\n    \"carts\",\n    \"cart_items\",\n    \"reservations\",\n    \"exchange_requests\",\n]",
   "outputs": []
  },
  {
   "id": "3d1b842e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "TABLE_DESCRIPTIONS = {\n    \"products\": \"Catalog product facts, including descriptions and care instructions.\",\n    \"product_colors\": \"All color options for each product.\",\n    \"product_sizes\": \"All size options for each product.\",\n    \"inventory\": \"Live stock by product, size, and store.\",\n    \"orders\": \"Existing customer orders and shipment summary fields.\",\n    \"order_items\": \"Line items attached to each order.\",\n    \"tracking_events\": \"Timestamped shipment updates for orders.\",\n    \"coupons\": \"Available coupon codes and discount rates.\",\n    \"carts\": \"Carts created while the agent is running.\",\n    \"cart_items\": \"Items added to carts while the agent is running.\",\n    \"reservations\": \"Pickup reservations created while the agent is running.\",\n    \"exchange_requests\": \"Exchange requests created while the agent is running.\",\n}",
   "outputs": []
  },
  {
   "id": "eef90c0e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def show_phoenix_link(jupyter_port=8888, phoenix_port=6006):\n    box_id = f\"phoenix-link-box-{uuid.uuid4().hex}\"\n    display(HTML(f\"\"\"\n    <div id=\"{box_id}\" style=\"\n        padding: 12px;\n        border: 1px solid #ddd;\n        border-radius: 8px;\n        background: #f8f8f8;\n        font-family: sans-serif;\n    \">\n      Preparing Phoenix link...\n    </div>\n\n    <script>\n    (function() {{\n        const current = new URL(window.location.href);\n        let phoenixUrl;\n\n        const jupyterPortPattern = \"p{jupyter_port}\";\n        const phoenixPortPattern = \"p{phoenix_port}\";\n\n        if (current.hostname.includes(jupyterPortPattern)) {{\n            // DLAI-style URL:\n            // s172-18-43-147p8888.lab-aws-staging.deeplearning.ai\n            // ->\n            // s172-18-43-147p6006.lab-aws-staging.deeplearning.ai\n            const phoenixHost = current.hostname.replace(\n                jupyterPortPattern,\n                phoenixPortPattern\n            );\n\n            phoenixUrl = current.protocol + \"//\" + phoenixHost + \"/\";\n        }} else {{\n            // Fallback:\n            // hostname + :6006\n            //\n            // Example:\n            // https://some-host.example.com/notebooks/foo.ipynb\n            // ->\n            // https://some-host.example.com:6006/\n            phoenixUrl = current.protocol + \"//\" + current.hostname + \":{phoenix_port}/\";\n        }}\n\n        const box = document.getElementById(\"{box_id}\");\n        box.innerHTML = `\n            <strong>Phoenix traces:</strong><br>\n            <a href=\"${{phoenixUrl}}\" target=\"_blank\" rel=\"noopener noreferrer\">\n                Open Phoenix UI\n            </a>\n            <br>\n            <small>${{phoenixUrl}}</small>\n        `;\n    }})();\n    </script>\n    \"\"\"))",
   "outputs": []
  },
  {
   "id": "ad70bdc0",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def display_tables():\n    existing_tables = set(list_table_names(connection))\n    for table_name in TABLE_ORDER:\n        if table_name not in existing_tables:\n            continue\n        rows = table_rows(connection, table_name)\n        display(\n            Markdown(\n                f\"### `{table_name}` ({len(rows)} rows)\\n{TABLE_DESCRIPTIONS[table_name]}\"\n            )\n        )\n        if rows:\n            display(pd.DataFrame(rows))\n        else:\n            display(Markdown(\"_No rows yet._\"))",
   "outputs": []
  },
  {
   "id": "a3b153f5",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def instrument_tool(tracer, spec: ToolSpec) -> ToolSpec:\n    @functools.wraps(spec.func)\n    def traced_func(*args, **kwargs):\n        with tracer.start_as_current_span(spec.name) as span:\n            span.set_attribute(\"openinference.span.kind\", \"TOOL\")\n            span.set_attribute(\"tool.name\", spec.name)\n            span.set_attribute(\"input.value\", json.dumps(kwargs, default=str))\n            span.set_attribute(\"input.mime_type\", \"application/json\")\n\n            result = spec.func(*args, **kwargs)\n\n            span.set_attribute(\"output.value\", json.dumps(result, default=str))\n            span.set_attribute(\"output.mime_type\", \"application/json\")\n            return result\n\n    return ToolSpec(\n        name=spec.name,\n        description=spec.description,\n        input_schema=spec.input_schema,\n        func=traced_func,\n    )",
   "outputs": []
  },
  {
   "id": "cdcdbb0c",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "repo = ApparelRepository(connection=connection)\ntool_registry = build_tool_registry(repo)",
   "outputs": []
  },
  {
   "id": "908c156e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "tracer = tracer_provider.get_tracer(\"ecommerce-agent\")",
   "outputs": []
  },
  {
   "id": "a44dadea",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "traced_tool_registry = {\n    name: instrument_tool(tracer, spec) for name, spec in tool_registry.items()\n}",
   "outputs": []
  },
  {
   "id": "409b760b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "agent = LLMAgent(\n    traced_tool_registry,\n    model_name=\"claude-haiku-4-5-20251001\",\n    temperature=0.0,\n)",
   "outputs": []
  },
  {
   "id": "3001525c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "@tracer.chain\ndef ask_agent(user_query: str):\n    response = agent.run(user_query)\n    return response.final_answer",
   "outputs": []
  }
 ]
}
