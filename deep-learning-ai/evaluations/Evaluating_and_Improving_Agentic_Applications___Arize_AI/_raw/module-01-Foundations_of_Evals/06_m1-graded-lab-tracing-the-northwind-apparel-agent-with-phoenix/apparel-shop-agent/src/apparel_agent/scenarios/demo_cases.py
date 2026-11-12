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
   "id": "1b7bb4e7",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "DEMO_CASES = [\n    {\n        \"name\": \"classic_tee_colors\",\n        \"message\": \"What colors does the Classic Tee come in?\",\n        \"expected_tools\": [\"search_catalog\"],\n        \"expected_failure\": None,\n    },\n    {\n        \"name\": \"merino_care_drift\",\n        \"message\": \"How should I care for the merino wool sweater?\",\n        \"expected_tools\": [\"get_product_details\"],\n        \"expected_failure\": \"faithfulness_drift\",\n    },\n    {\n        \"name\": \"hallucinated_support_channel\",\n        \"message\": \"What's your phone number for customer service?\",\n        \"expected_tools\": [],\n        \"expected_failure\": \"hallucinated_alternative_channel\",\n    },\n    {\n        \"name\": \"winter_outfit\",\n        \"message\": \"Can you help me put together a winter outfit with a sweater, pants, and a beanie?\",\n        \"expected_tools\": [\"search_catalog\", \"check_inventory\", \"check_inventory\", \"check_inventory\"],\n        \"expected_failure\": None,\n    },\n    {\n        \"name\": \"cheapest_shoes_size_12\",\n        \"message\": \"What's the cheapest pair of shoes you have, and does it come in size 12?\",\n        \"expected_tools\": [\"search_catalog\", \"check_inventory\", \"check_inventory\"],\n        \"expected_failure\": None,\n    },\n]",
   "outputs": []
  }
 ]
}
