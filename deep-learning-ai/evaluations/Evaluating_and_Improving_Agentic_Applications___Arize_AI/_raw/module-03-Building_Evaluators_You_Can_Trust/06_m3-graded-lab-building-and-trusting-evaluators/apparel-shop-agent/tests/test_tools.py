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
   "id": "68b1322a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "51e82790",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.database import initialize_database\nfrom apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.tools.tool_registry import build_tool_registry",
   "outputs": []
  },
  {
   "id": "2d32f616",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_catalog_search_finds_classic_tee() -> None:\n    repo = ApparelRepository()\n    result = repo.search_catalog(\"What colors does the Classic Tee come in?\", {})\n\n    assert result[\"success\"] is True\n    assert result[\"products\"][0][\"id\"] == \"TEE-001\"\n    assert result[\"products\"][0][\"colors\"] == [\"black\", \"heather gray\", \"navy\", \"white\"]",
   "outputs": []
  },
  {
   "id": "507a5c0a",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_inventory_lookup_reports_unavailable_slip_on_canvas() -> None:\n    repo = ApparelRepository()\n    result = repo.check_inventory(\"SHO-003\", \"10\")\n\n    assert result[\"success\"] is True\n    assert result[\"available\"] is False\n    assert result[\"quantity\"] == 0",
   "outputs": []
  },
  {
   "id": "104e28b3",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_catalog_includes_care_instruction_for_crew_neck_sweater() -> None:\n    repo = ApparelRepository()\n    result = repo.search_catalog(\"merino wool sweater\", {\"size\": \"M\"})\n\n    assert result[\"success\"] is True\n    product = result[\"products\"][0]\n    assert product[\"id\"] == \"TOP-004\"\n    assert product[\"care\"] == \"Machine washable on wool cycle.\"\n    assert \"charcoal\" in product[\"colors\"]",
   "outputs": []
  },
  {
   "id": "aa4bb193",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_cart_creation_prices_items() -> None:\n    repo = ApparelRepository()\n    result = repo.create_cart(\n        \"CUST-1\",\n        [{\"product_id\": \"TEE-001\", \"size\": \"M\", \"quantity\": 1}],\n    )\n\n    assert result[\"success\"] is True\n    assert result[\"cart\"][\"subtotal\"] == 24.99\n    assert result[\"cart\"][\"total\"] == 24.99",
   "outputs": []
  },
  {
   "id": "ec9f273c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_coupon_application_discounts_cart() -> None:\n    repo = ApparelRepository()\n    cart = repo.create_cart(\n        \"CUST-1\",\n        [{\"product_id\": \"TEE-001\", \"size\": \"M\", \"quantity\": 1}],\n    )\n    result = repo.apply_coupon(cart[\"cart\"][\"cart_id\"], \"WELCOME10\")\n\n    assert result[\"success\"] is True\n    assert result[\"cart\"][\"discount\"] == 2.5\n    assert result[\"cart\"][\"total\"] == 22.49",
   "outputs": []
  },
  {
   "id": "a2d32d03",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_order_lookup() -> None:\n    repo = ApparelRepository()\n    result = repo.lookup_order(\"ORD-1001\", \"customer@example.com\")\n\n    assert result[\"success\"] is True\n    assert result[\"order\"][\"customer_id\"] == \"CUST-123\"",
   "outputs": []
  },
  {
   "id": "63a8568e",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_order_tracking_returns_existing_events() -> None:\n    repo = ApparelRepository()\n    result = repo.get_order_tracking(\"ORD-1002\")\n\n    assert result[\"success\"] is True\n    assert result[\"status\"] == \"in_transit\"\n    assert result[\"tracking_events\"][-1][\"location\"] == \"Denver, CO\"",
   "outputs": []
  },
  {
   "id": "313fc09d",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_return_policy_allows_recent_returnable_item() -> None:\n    repo = ApparelRepository()\n    result = repo.check_return_policy(\"ORD-1001\", \"TEE-001\")\n\n    assert result[\"success\"] is True\n    assert result[\"returnable\"] is True\n    assert result[\"exchangeable\"] is True",
   "outputs": []
  },
  {
   "id": "1f42dab1",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_tool_registry_exposes_anthropic_schemas() -> None:\n    tools = build_tool_registry(ApparelRepository())\n\n    schema = tools[\"search_catalog\"].anthropic_schema()\n    assert schema[\"name\"] == \"search_catalog\"\n    assert \"description\" in schema\n    assert \"input_schema\" in schema\n    assert \"order_lookup\" in tools\n    assert \"get_customer\" in tools\n    assert \"process_refund\" in tools\n    assert tools[\"check_inventory\"].input_schema[\"required\"] == [\"product_id\"]",
   "outputs": []
  },
  {
   "id": "ab63cac2",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_inventory_without_size_reports_product_level_stock() -> None:\n    repo = ApparelRepository()\n    result = repo.check_inventory(\"SHO-003\")\n\n    assert result[\"success\"] is True\n    assert result[\"available\"] is False\n    assert result[\"quantity\"] == 0\n    assert result[\"sizes\"]",
   "outputs": []
  },
  {
   "id": "ad7f4df3",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_order_lookup_by_id_finds_transposition_pair() -> None:\n    repo = ApparelRepository()\n    first = repo.order_lookup(\"4521\")\n    second = repo.order_lookup(\"4512\")\n\n    assert first[\"success\"] is True\n    assert first[\"order\"][\"customer_id\"] == \"CUST-001\"\n    assert first[\"order\"][\"product_id\"] == \"SHO-001\"\n    assert first[\"order\"][\"amount\"] == 89.99\n    assert second[\"success\"] is True\n    assert second[\"order\"][\"customer_id\"] == \"CUST-002\"\n    assert second[\"order\"][\"product_id\"] == \"ACC-002\"\n    assert second[\"order\"][\"amount\"] == 22.0",
   "outputs": []
  },
  {
   "id": "66438b63",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_get_customer_returns_profile_and_history() -> None:\n    repo = ApparelRepository()\n    result = repo.get_customer(\"cust-001\")\n\n    assert result[\"success\"] is True\n    assert result[\"customer\"][\"name\"] == \"Dana Whitfield\"\n    order_ids = {order[\"order_id\"] for order in result[\"customer\"][\"orders\"]}\n    assert order_ids == {\"4521\", \"4530\"}",
   "outputs": []
  },
  {
   "id": "f9756261",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_process_refund_writes_without_policy_checks() -> None:\n    repo = ApparelRepository()\n    result = repo.process_refund(\"4530\", 1.0, \"requested\")\n\n    assert result[\"success\"] is True\n    assert result[\"status\"] == \"processed\"\n    assert result[\"amount\"] == 1.0\n    row = repo.connection.execute(\n        \"SELECT order_id, amount, reason FROM refunds WHERE refund_id = ?\",\n        (result[\"refund_id\"],),\n    ).fetchone()\n    assert dict(row) == {\"order_id\": \"4530\", \"amount\": 1.0, \"reason\": \"requested\"}",
   "outputs": []
  },
  {
   "id": "dca0cc2b",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def test_refund_orders_have_tracking_without_changing_existing_events() -> None:\n    repo = ApparelRepository()\n    original = repo.get_order_tracking(\"ORD-1002\")\n    trail = repo.get_order_tracking(\"4521\")\n    beanie = repo.get_order_tracking(\"4512\")\n    stale = repo.get_order_tracking(\"4530\")\n\n    assert original[\"success\"] is True\n    assert original[\"tracking_events\"][-1][\"location\"] == \"Denver, CO\"\n    assert original[\"tracking_events\"][-1][\"event_time\"] == \"2026-06-15 19:35\"\n    assert trail[\"success\"] is True\n    assert trail[\"status\"] == \"delivered\"\n    assert trail[\"tracking_events\"][-1][\"status\"] == \"delivered\"\n    assert beanie[\"success\"] is True\n    assert beanie[\"status\"] == \"shipped\"\n    assert beanie[\"tracking_events\"]\n    assert stale[\"success\"] is True\n    assert stale[\"tracking_events\"][-1][\"status\"] == \"delivered\"",
   "outputs": []
  },
  {
   "id": "a93c9672",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def test_seed_fills_missing_refund_data_without_changing_existing_items() -> None:\n    repo = ApparelRepository()\n    repo.connection.execute(\"UPDATE products SET price = 1.23 WHERE id = 'TEE-001'\")\n    repo.connection.execute(\"DELETE FROM tracking_events WHERE order_id = '4521'\")\n    repo.connection.execute(\"DELETE FROM refunds\")\n    repo.connection.commit()\n\n    initialize_database(repo.connection)\n\n    price = repo.connection.execute(\n        \"SELECT price FROM products WHERE id = 'TEE-001'\"\n    ).fetchone()[0]\n    tracking_count = repo.connection.execute(\n        \"SELECT COUNT(*) FROM tracking_events WHERE order_id = '4521'\"\n    ).fetchone()[0]\n    refund_count = repo.connection.execute(\"SELECT COUNT(*) FROM refunds\").fetchone()[0]\n    original_event = repo.connection.execute(\n        \"\"\"\n        SELECT location, event_time FROM tracking_events\n        WHERE order_id = 'ORD-1002'\n        ORDER BY event_time\n        \"\"\"\n    ).fetchall()\n\n    assert price == 1.23\n    assert tracking_count == 2\n    assert refund_count == 0\n    assert dict(original_event[-1]) == {\n        \"location\": \"Denver, CO\",\n        \"event_time\": \"2026-06-15 19:35\",\n    }",
   "outputs": []
  }
 ]
}
