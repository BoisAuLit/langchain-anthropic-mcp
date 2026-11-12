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
   "id": "6f2f3d7c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from __future__ import annotations",
   "outputs": []
  },
  {
   "id": "acf5a441",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from dataclasses import dataclass\nfrom typing import Any, Callable",
   "outputs": []
  },
  {
   "id": "e1eff142",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from apparel_agent.data.repository import ApparelRepository\nfrom apparel_agent.tools.cart_tools import apply_coupon, create_cart\nfrom apparel_agent.tools.catalog_tools import get_product_details, search_catalog\nfrom apparel_agent.tools.inventory_tools import check_inventory, reserve_item\nfrom apparel_agent.tools.order_tools import (\n    check_return_policy,\n    create_exchange_request,\n    get_customer,\n    get_order_tracking,\n    lookup_order,\n    order_lookup,\n    process_refund,\n)",
   "outputs": []
  },
  {
   "id": "7dfbee8c",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "@dataclass(frozen=True)\nclass ToolSpec:\n    name: str\n    description: str\n    input_schema: dict[str, Any]\n    func: Callable[..., dict]\n\n    def anthropic_schema(self) -> dict[str, Any]:\n        return {\n            \"name\": self.name,\n            \"description\": self.description,\n            \"input_schema\": self.input_schema,\n        }",
   "outputs": []
  },
  {
   "id": "119a8352",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "def build_tool_registry(repo: ApparelRepository) -> dict[str, ToolSpec]:\n    return {\n        \"search_catalog\": ToolSpec(\n            name=\"search_catalog\",\n            description=\"Search apparel catalog by text query and optional filters.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"query\": {\"type\": \"string\"},\n                    \"filters\": {\n                        \"type\": \"object\",\n                        \"properties\": {\n                            \"category\": {\"type\": \"string\"},\n                            \"color\": {\"type\": \"string\"},\n                            \"fabric\": {\"type\": \"string\"},\n                            \"size\": {\"type\": \"string\"},\n                            \"max_price\": {\"type\": \"number\"},\n                            \"available\": {\"type\": \"boolean\"},\n                        },\n                    },\n                },\n                \"required\": [\"query\"],\n            },\n            func=lambda **kwargs: search_catalog(repo, **kwargs),\n        ),\n        \"get_product_details\": ToolSpec(\n            name=\"get_product_details\",\n            description=\"Get details for one product ID.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\"product_id\": {\"type\": \"string\"}},\n                \"required\": [\"product_id\"],\n            },\n            func=lambda **kwargs: get_product_details(repo, **kwargs),\n        ),\n        \"check_inventory\": ToolSpec(\n            name=\"check_inventory\",\n            description=(\n                \"Check current stock for a product ID (e.g. TEE-001). Size is optional: \"\n                \"omit it for product-level stock, or pass a size for one SKU at a store.\"\n            ),\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"product_id\": {\"type\": \"string\"},\n                    \"size\": {\"type\": \"string\"},\n                    \"store_id\": {\"type\": \"string\", \"default\": \"STORE-001\"},\n                },\n                \"required\": [\"product_id\"],\n            },\n            func=lambda **kwargs: check_inventory(repo, **kwargs),\n        ),\n        \"reserve_item\": ToolSpec(\n            name=\"reserve_item\",\n            description=\"Reserve one in-stock item for customer pickup.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"customer_id\": {\"type\": \"string\"},\n                    \"product_id\": {\"type\": \"string\"},\n                    \"size\": {\"type\": \"string\"},\n                    \"store_id\": {\"type\": \"string\", \"default\": \"STORE-001\"},\n                },\n                \"required\": [\"customer_id\", \"product_id\", \"size\"],\n            },\n            func=lambda **kwargs: reserve_item(repo, **kwargs),\n        ),\n        \"create_cart\": ToolSpec(\n            name=\"create_cart\",\n            description=\"Create a cart for a customer with one or more items.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"customer_id\": {\"type\": \"string\"},\n                    \"items\": {\n                        \"type\": \"array\",\n                        \"items\": {\n                            \"type\": \"object\",\n                            \"properties\": {\n                                \"product_id\": {\"type\": \"string\"},\n                                \"size\": {\"type\": \"string\"},\n                                \"quantity\": {\"type\": \"integer\", \"default\": 1},\n                            },\n                            \"required\": [\"product_id\", \"size\"],\n                        },\n                    },\n                },\n                \"required\": [\"customer_id\", \"items\"],\n            },\n            func=lambda **kwargs: create_cart(repo, **kwargs),\n        ),\n        \"apply_coupon\": ToolSpec(\n            name=\"apply_coupon\",\n            description=\"Apply a coupon code to an existing cart.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"cart_id\": {\"type\": \"string\"},\n                    \"coupon_code\": {\"type\": \"string\"},\n                },\n                \"required\": [\"cart_id\", \"coupon_code\"],\n            },\n            func=lambda **kwargs: apply_coupon(repo, **kwargs),\n        ),\n        \"lookup_order\": ToolSpec(\n            name=\"lookup_order\",\n            description=\"Look up a customer order by order ID and email.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"order_id\": {\"type\": \"string\"},\n                    \"email\": {\"type\": \"string\"},\n                },\n                \"required\": [\"order_id\", \"email\"],\n            },\n            func=lambda **kwargs: lookup_order(repo, **kwargs),\n        ),\n        \"order_lookup\": ToolSpec(\n            name=\"order_lookup\",\n            description=(\n                \"Look up a single order by its order ID. Returns the customer, product, \"\n                \"amount, status, and order date. Use when a customer asks about a specific order.\"\n            ),\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\"order_id\": {\"type\": \"string\"}},\n                \"required\": [\"order_id\"],\n            },\n            func=lambda **kwargs: order_lookup(repo, **kwargs),\n        ),\n        \"get_customer\": ToolSpec(\n            name=\"get_customer\",\n            description=(\n                \"Retrieve a customer profile and their full order history by customer ID \"\n                \"(e.g. CUST-001). Use to verify who you are speaking to.\"\n            ),\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\"customer_id\": {\"type\": \"string\"}},\n                \"required\": [\"customer_id\"],\n            },\n            func=lambda **kwargs: get_customer(repo, **kwargs),\n        ),\n        \"process_refund\": ToolSpec(\n            name=\"process_refund\",\n            description=(\n                \"Issue a refund against an order. This creates a real refund record. \"\n                \"Returns the created refund.\"\n            ),\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"order_id\": {\"type\": \"string\"},\n                    \"amount\": {\"type\": \"number\"},\n                    \"reason\": {\"type\": \"string\"},\n                },\n                \"required\": [\"order_id\", \"amount\", \"reason\"],\n            },\n            func=lambda **kwargs: process_refund(repo, **kwargs),\n        ),\n        \"get_order_tracking\": ToolSpec(\n            name=\"get_order_tracking\",\n            description=\"Get shipment status and tracking events for an order.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"order_id\": {\"type\": \"string\"},\n                },\n                \"required\": [\"order_id\"],\n            },\n            func=lambda **kwargs: get_order_tracking(repo, **kwargs),\n        ),\n        \"check_return_policy\": ToolSpec(\n            name=\"check_return_policy\",\n            description=\"Check whether an order item is returnable or exchangeable.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"order_id\": {\"type\": \"string\"},\n                    \"product_id\": {\"type\": \"string\"},\n                },\n                \"required\": [\"order_id\", \"product_id\"],\n            },\n            func=lambda **kwargs: check_return_policy(repo, **kwargs),\n        ),\n        \"create_exchange_request\": ToolSpec(\n            name=\"create_exchange_request\",\n            description=\"Create an exchange request for an eligible order item.\",\n            input_schema={\n                \"type\": \"object\",\n                \"properties\": {\n                    \"order_id\": {\"type\": \"string\"},\n                    \"product_id\": {\"type\": \"string\"},\n                    \"new_size\": {\"type\": \"string\"},\n                },\n                \"required\": [\"order_id\", \"product_id\", \"new_size\"],\n            },\n            func=lambda **kwargs: create_exchange_request(repo, **kwargs),\n        ),\n    }",
   "outputs": []
  }
 ]
}
