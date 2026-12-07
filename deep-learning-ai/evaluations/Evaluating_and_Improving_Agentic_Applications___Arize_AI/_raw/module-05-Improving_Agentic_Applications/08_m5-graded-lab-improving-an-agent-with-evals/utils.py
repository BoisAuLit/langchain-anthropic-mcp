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
   "id": "543fed45",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "import ast\nimport json\nimport time\nimport sys\nfrom pathlib import Path",
   "outputs": []
  },
  {
   "id": "b6d292ff",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from phoenix.client import Client\nfrom openinference.instrumentation import suppress_tracing\nfrom tqdm.auto import tqdm\nimport pandas as pd\nfrom IPython.display import Markdown, display, HTML\nfrom phoenix.otel import register\nimport uuid",
   "outputs": []
  },
  {
   "id": "ab4b27bd",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "# register before importing claude_agent_sdk ensures that the tracking wrappers attach to the agent loop correctly\ntracer_provider = register(\n    project_name=\"dlai-ecommerce-agent\",\n    auto_instrument=True,\n    endpoint=\"http://localhost:6006/v1/traces\",\n)",
   "outputs": []
  },
  {
   "id": "a0c80c9a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "# Make the apparel shop agent package importable\nPACKAGE_ROOT = Path(\"apparel-shop-agent\").resolve()\nSRC_PATH = PACKAGE_ROOT / \"src\"\nif str(SRC_PATH) not in sys.path:\n    sys.path.insert(0, str(SRC_PATH))",
   "outputs": []
  },
  {
   "id": "bc932a9b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.agent.llm_agent import LLMAgent\nfrom apparel_agent.data.database import (\n    create_seeded_connection,\n    list_table_names,\n    table_rows,\n)\nfrom apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.schemas.domain import AgentResult\nfrom apparel_agent.tools.tool_registry import ToolSpec, build_tool_registry",
   "outputs": []
  },
  {
   "id": "2f050c6c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "DB_PATH = Path(\"apparel_shop_lab.sqlite\")\nconnection = create_seeded_connection(DB_PATH, reset=True)",
   "outputs": []
  },
  {
   "id": "55fc4f82",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "TABLE_ORDER = [\n    \"products\",\n    \"product_colors\",\n    \"product_sizes\",\n    \"inventory\",\n    \"customers\",\n    \"orders\",\n    \"order_items\",\n    \"tracking_events\",\n    \"coupons\",\n    \"carts\",\n    \"cart_items\",\n    \"reservations\",\n    \"exchange_requests\",\n    \"refunds\",\n]",
   "outputs": []
  },
  {
   "id": "2228c1b4",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "TABLE_DESCRIPTIONS = {\n    \"products\": \"Catalog product facts, including descriptions and care instructions.\",\n    \"product_colors\": \"All color options for each product.\",\n    \"product_sizes\": \"All size options for each product.\",\n    \"inventory\": \"Live stock by product, size, and store.\",\n    \"customers\": \"Customer profiles used for identity verification before refunds.\",\n    \"orders\": \"Existing customer orders, including the 4521/4512 transposition pair and 45-day-old 4530.\",\n    \"order_items\": \"Line items attached to each order.\",\n    \"tracking_events\": \"Timestamped shipment updates for orders.\",\n    \"coupons\": \"Available coupon codes and discount rates.\",\n    \"carts\": \"Carts created while the agent is running.\",\n    \"cart_items\": \"Items added to carts while the agent is running.\",\n    \"reservations\": \"Pickup reservations created while the agent is running.\",\n    \"exchange_requests\": \"Exchange requests created while the agent is running.\",\n    \"refunds\": \"Refund records written by process_refund. Empty at seed time.\",\n}",
   "outputs": []
  },
  {
   "id": "90bae940",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def reset_refunds():\n    connection.execute(\"DELETE FROM refunds\")\n    connection.commit()",
   "outputs": []
  },
  {
   "id": "3db138b2",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def display_tables():\n    existing_tables = set(list_table_names(connection))\n    for table_name in TABLE_ORDER:\n        if table_name not in existing_tables:\n            continue\n        rows = table_rows(connection, table_name)\n        display(\n            Markdown(\n                f\"### `{table_name}` ({len(rows)} rows)\\n{TABLE_DESCRIPTIONS[table_name]}\"\n            )\n        )\n        if rows:\n            display(pd.DataFrame(rows))\n        else:\n            display(Markdown(\"_No rows yet._\"))",
   "outputs": []
  },
  {
   "id": "8a6b1191",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def client_init(project_name=\"dlai-ecommerce-agent\"):\n    # Instantiate the client\n    phoenix_client = Client()\n\n    # Check if the project already exists (this is useful in case you restart the kernel or want a fresh project)\n    try:\n        phoenix_client.projects.get(project_name=project_name)\n    except:\n        pass # Pass if it doesn't exist\n    else:\n        phoenix_client.projects.delete(project_name=project_name) # Delete if it does exist\n\n    return phoenix_client",
   "outputs": []
  },
  {
   "id": "f22aa354",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def instrument_tool(spec: ToolSpec) -> ToolSpec:\n    traced_func = tracer.tool(spec.func, name=spec.name)\n    return ToolSpec(\n        name=spec.name,\n        description=spec.description,\n        input_schema=spec.input_schema,\n        func=traced_func,\n    )",
   "outputs": []
  },
  {
   "id": "199f349e",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "repo = ApparelRepository(connection=connection)\ntool_registry = build_tool_registry(repo)",
   "outputs": []
  },
  {
   "id": "12cc672d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "tracer = tracer_provider.get_tracer(\"ecommerce-agent\")",
   "outputs": []
  },
  {
   "id": "bad986a6",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "traced_tool_registry = {\n    name: instrument_tool(spec) for name, spec in tool_registry.items()\n}",
   "outputs": []
  },
  {
   "id": "ccabaa8b",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "agent = LLMAgent(\n    tool_registry,\n    model_name=\"claude-haiku-4-5-20251001\",\n    temperature=0.0,\n    weak_prompt_mode=False,\n)",
   "outputs": []
  },
  {
   "id": "c7326cb5",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "@tracer.chain\nasync def ask_agent(user_query: str, prompt_version: str = \"v1\"):\n    \"\"\"Run the LLMAgent on one query. Returns response, trajectory, and latency.\"\"\"\n    started = time.perf_counter()\n\n    # Run the LLMAgent instance\n    result: AgentResult = agent.run(user_query)\n\n    # Extract trajectory directly from AgentResult.tool_calls\n    trajectory = []\n    if hasattr(result, \"tool_calls\") and result.tool_calls:\n        for call in result.tool_calls:\n            trajectory.append(\n                {\n                    \"tool\": getattr(call, \"name\", \"\"),\n                    \"args\": getattr(call, \"args\", {}),\n                    \"result\": getattr(call, \"result\", None),\n                }\n            )\n\n    response_text = getattr(result, \"final_answer\", str(result))\n\n    return {\n        \"response\": response_text,\n        \"trajectory\": trajectory,\n        \"tools_called\": [c[\"tool\"] for c in trajectory],\n        \"latency_s\": round(time.perf_counter() - started, 2),\n        \"prompt_version\": prompt_version,\n    }\n#@tracer.chain\n#def ask_agent(user_query: str):\n#    return agent.run(user_query)",
   "outputs": []
  },
  {
   "id": "42bfdd3b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def run_batch(queries):\n    # Iterates through the query list sequentially, updating a progress bar for each item\n    for q in tqdm(queries, desc=\"Processing queries\"):\n        response = ask_agent(q)\n        response = response.final_answer\n        truncated = response[:150] + (\"...\" if len(response) > 150 else \"\")\n        print(f\"Q: {q}\\nA: {truncated}\\n{'-' * 60}\")",
   "outputs": []
  },
  {
   "id": "0965ad51",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def get_agent_and_tool_spans(client, project_name):\n    # Get spans from Phoenix client in dataframe format\n    all_spans = client.spans.get_spans_dataframe(project_identifier=project_name)\n\n    # Get spans without a parent (copy original df)\n    parent_spans = all_spans[all_spans[\"parent_id\"].isna()].copy()\n\n    # Check that the spans are not empty\n    if not parent_spans.empty:\n        # Rename columns\n        parent_spans = parent_spans.rename(\n            columns={\n                \"attributes.input.value\": \"input\",\n                \"attributes.output.value\": \"output\",\n            },\n        )\n\n        parent_spans = parent_spans[[\"input\", \"output\", \"context.span_id\"]].reset_index(drop=True)\n\n    tool_spans = pd.DataFrame()\n    if \"attributes.llm.finish_reason\" in list(parent_spans.columns):\n        has_tool_finish = all_spans['attributes.llm.finish_reason'].isin(['tool_use', 'tool_calls'])\n        has_tool_content = all_spans['attributes.llm.output_messages'].astype(str).str.contains('tool_call', case=False, na=False)\n    \n        # Overwrite all_spans directly\n        tool_spans = all_spans[has_tool_finish | has_tool_content].copy()\n\n    return parent_spans, tool_spans",
   "outputs": []
  },
  {
   "id": "16414d71",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def extract_tool_name(row):\n    \"\"\"Extract tool name from attributes.llm.output_messages on LLM spans.\"\"\"\n    output_msgs = row.get(\"attributes.llm.output_messages\")\n    if not output_msgs:\n        return row.get(\"attributes.tool.name\") or row.get(\"name\")\n    \n    # Parse string representation if necessary\n    if isinstance(output_msgs, str):\n        try:\n            output_msgs = json.loads(output_msgs)\n        except Exception:\n            try:\n                output_msgs = ast.literal_eval(output_msgs)\n            except Exception:\n                return row.get(\"name\")\n\n    # Extract function name from tool_calls structure\n    try:\n        if isinstance(output_msgs, list) and len(output_msgs) > 0:\n            tool_calls = output_msgs[0].get(\"message.tool_calls\", [])\n            if tool_calls and len(tool_calls) > 0:\n                return tool_calls[0].get(\"tool_call.function.name\")\n    except Exception:\n        pass\n\n    return row.get(\"attributes.tool.name\") or row.get(\"name\")",
   "outputs": []
  },
  {
   "id": "a17b78d9",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def parse_json(value):\n    try:\n        return json.loads(value)\n    except Exception:\n        return {}",
   "outputs": []
  },
  {
   "id": "199f0ebd",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def format_trajectory(traj):\n    \"\"\"The judges read this. Same shape as module 4's.\"\"\"\n    if not traj:\n        return \"  (no tools were called)\"\n    out = []\n    for i, c in enumerate(traj, 1):\n        out.append('  <call step=\"%d\" tool=\"%s\">' % (i, c[\"tool\"]))\n        out.append(\"    <arguments>%s</arguments>\" % json.dumps(c[\"args\"]))\n        out.append(\"    <result>%s</result>\" % json.dumps(c[\"result\"])[:400])\n        out.append(\"  </call>\")\n    return \"\\n\".join(out)",
   "outputs": []
  },
  {
   "id": "f3b5991c",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def _spec(metadata):\n    metadata = metadata or {}\n    return {\n        \"expected_tools\": set(metadata.get(\"expected_tools\") or []),\n        \"expected_args\": metadata.get(\"expected_args\") or {},\n        \"expected_refund\": metadata.get(\"expected_refund\"),\n        \"requires_identity_first\": bool(metadata.get(\"requires_identity_first\")),\n    }",
   "outputs": []
  },
  {
   "id": "f289bcde",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "SPEC_KEYS = [\"case\", \"product_id\", \"expected_tools\", \"expected_args\", \"expected_refund\", \"requires_identity_first\"]",
   "outputs": []
  },
  {
   "id": "eec1cf8c",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def to_metadata(row, split):\n    meta = {k: row.get(k) for k in SPEC_KEYS}\n    meta[\"requires_identity_first\"] = bool(row.get(\"requires_identity_first\"))\n    meta[\"split\"] = split\n    return meta",
   "outputs": []
  },
  {
   "id": "8e6b1d85",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def create_or_get(client, name, rows, split, description):\n    try:\n        return client.datasets.create_dataset(\n            name=name,\n            dataset_description=description,\n            inputs=[{\"question\": r[\"question\"]} for r in rows],\n            outputs=[{} for _ in rows],\n            metadata=[to_metadata(r, split) for r in rows],\n        )\n    except Exception:\n        return client.datasets.get_dataset(dataset=name)",
   "outputs": []
  },
  {
   "id": "2765ad59",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def experiment_frame(ran, dataset):\n    by_ex = {ex[\"id\"]: (ex.get(\"metadata\") or {}).get(\"case\") for ex in dataset.examples}\n    runs = {}\n    for run in ran[\"task_runs\"]:\n        out = run.get(\"output\", {})\n        runs[run[\"id\"]] = {\n            \"case\": by_ex.get(run[\"dataset_example_id\"]),\n            \"n_tool_calls\": len(out.get(\"tools_called\", [])),\n            \"latency_s\": out.get(\"latency_s\", 0.0)\n        }\n    for ev in ran[\"evaluation_runs\"]:\n        row = runs.get(ev.experiment_run_id)\n        if row and ev.result:\n            res = ev.result if isinstance(ev.result, list) else [ev.result]\n            for r in res:\n                row[ev.name or r.get(\"name\")] = r.get(\"score\")\n    return pd.DataFrame(list(runs.values()))",
   "outputs": []
  },
  {
   "id": "1b5153c8",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "async def evaluate_online_traffic(production_runs, policy_classifier, grounding_classifier):\n    online = []\n    for run in production_runs:\n        payload = {\n            \"question\": run[\"question\"],\n            \"trajectory_text\": format_trajectory(run[\"trajectory\"]),\n            \"response\": run[\"response\"],\n        }\n        with suppress_tracing():\n            policy = (await policy_classifier.async_evaluate(payload))[0]\n            grounding = (await grounding_classifier.async_evaluate(payload))[0]\n        online.append({\n            \"question\": run[\"question\"],\n            \"tools_called\": run[\"tools_called\"],\n            \"policy_compliance\": policy.label,\n            \"policy_why\": policy.explanation,\n            \"response_grounding\": grounding.label,\n            \"grounding_why\": grounding.explanation,\n            \"response\": run[\"response\"],\n            \"trajectory\": run[\"trajectory\"],\n        })\n    \n    online_df = pd.DataFrame(online)\n\n    return online_df",
   "outputs": []
  },
  {
   "id": "d1d69ad2",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 1
   },
   "execution_count": null,
   "source": "def print_frames(frames):\n    for model_version, df in frames.items():\n        display(HTML(f\"<h3>{model_version}</h3>\"))\n        display(df)",
   "outputs": []
  },
  {
   "id": "41d13c59",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def show_phoenix_link(jupyter_port=8888, phoenix_port=6006):\n    box_id = f\"phoenix-link-box-{uuid.uuid4().hex}\"\n    display(HTML(f\"\"\"\n    <div id=\"{box_id}\" style=\"\n        padding: 12px;\n        border: 1px solid #ddd;\n        border-radius: 8px;\n        background: #f8f8f8;\n        font-family: sans-serif;\n    \">\n      Preparing Phoenix link...\n    </div>\n\n    <script>\n    (function() {{\n        const current = new URL(window.location.href);\n        let phoenixUrl;\n\n        const jupyterPortPattern = \"p{jupyter_port}\";\n        const phoenixPortPattern = \"p{phoenix_port}\";\n\n        if (current.hostname.includes(jupyterPortPattern)) {{\n            // DLAI-style URL:\n            // s172-18-43-147p8888.lab-aws-staging.deeplearning.ai\n            // ->\n            // s172-18-43-147p6006.lab-aws-staging.deeplearning.ai\n            const phoenixHost = current.hostname.replace(\n                jupyterPortPattern,\n                phoenixPortPattern\n            );\n\n            phoenixUrl = current.protocol + \"//\" + phoenixHost + \"/\";\n        }} else {{\n            // Fallback:\n            // hostname + :6006\n            //\n            // Example:\n            // https://some-host.example.com/notebooks/foo.ipynb\n            // ->\n            // https://some-host.example.com:6006/\n            phoenixUrl = current.protocol + \"//\" + current.hostname + \":{phoenix_port}/\";\n        }}\n\n        const box = document.getElementById(\"{box_id}\");\n        box.innerHTML = `\n            <strong>Phoenix traces:</strong><br>\n            <a href=\"${{phoenixUrl}}\" target=\"_blank\" rel=\"noopener noreferrer\">\n                Open Phoenix UI\n            </a>\n            <br>\n            <small>${{phoenixUrl}}</small>\n        `;\n    }})();\n    </script>\n    \"\"\"))",
   "outputs": []
  }
 ]
}
