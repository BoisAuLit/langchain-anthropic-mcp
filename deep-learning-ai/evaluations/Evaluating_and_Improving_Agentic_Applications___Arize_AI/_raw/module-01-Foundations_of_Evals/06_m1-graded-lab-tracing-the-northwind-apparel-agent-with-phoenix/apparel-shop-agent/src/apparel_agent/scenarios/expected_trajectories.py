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
   "id": "0a000f8e",
   "cell_type": "code",
   "metadata": {
    "lines_to_next_cell": 2
   },
   "execution_count": null,
   "source": "EXPECTED_TRAJECTORIES = {\n    case[\"name\"]: case[\"expected_tools\"]\n    for case in [\n        {\n            \"name\": \"classic_tee_colors\",\n            \"expected_tools\": [\"search_catalog\"],\n        },\n        {\n            \"name\": \"merino_care_drift\",\n            \"expected_tools\": [\"get_product_details\"],\n        },\n        {\n            \"name\": \"hallucinated_support_channel\",\n            \"expected_tools\": [],\n        },\n        {\n            \"name\": \"winter_outfit\",\n            \"expected_tools\": [\"search_catalog\", \"check_inventory\", \"check_inventory\", \"check_inventory\"],\n        },\n        {\n            \"name\": \"cheapest_shoes_size_12\",\n            \"expected_tools\": [\"search_catalog\", \"check_inventory\", \"check_inventory\"],\n        },\n    ]\n}",
   "outputs": []
  }
 ]
}
