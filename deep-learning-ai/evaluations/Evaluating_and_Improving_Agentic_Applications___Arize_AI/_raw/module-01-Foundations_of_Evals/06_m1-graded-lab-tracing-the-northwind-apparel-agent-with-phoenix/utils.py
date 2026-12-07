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
   "id": "a8f74236",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "from IPython.display import HTML, display\nimport uuid",
   "outputs": []
  },
  {
   "id": "c9f14b4f",
   "cell_type": "code",
   "metadata": {},
   "execution_count": null,
   "source": "def show_phoenix_link(jupyter_port=8888, phoenix_port=6006):\n    box_id = f\"phoenix-link-box-{uuid.uuid4().hex}\"\n    display(HTML(f\"\"\"\n    <div id=\"{box_id}\" style=\"\n        padding: 12px;\n        border: 1px solid #ddd;\n        border-radius: 8px;\n        background: #f8f8f8;\n        font-family: sans-serif;\n    \">\n      Preparing Phoenix link...\n    </div>\n\n    <script>\n    (function() {{\n        const current = new URL(window.location.href);\n        let phoenixUrl;\n\n        const jupyterPortPattern = \"p{jupyter_port}\";\n        const phoenixPortPattern = \"p{phoenix_port}\";\n\n        if (current.hostname.includes(jupyterPortPattern)) {{\n            // DLAI-style URL:\n            // s172-18-43-147p8888.lab-aws-staging.deeplearning.ai\n            // ->\n            // s172-18-43-147p6006.lab-aws-staging.deeplearning.ai\n            const phoenixHost = current.hostname.replace(\n                jupyterPortPattern,\n                phoenixPortPattern\n            );\n\n            phoenixUrl = current.protocol + \"//\" + phoenixHost + \"/\";\n        }} else {{\n            // Fallback:\n            // hostname + :6006\n            //\n            // Example:\n            // https://some-host.example.com/notebooks/foo.ipynb\n            // ->\n            // https://some-host.example.com:6006/\n            phoenixUrl = current.protocol + \"//\" + current.hostname + \":{phoenix_port}/\";\n        }}\n\n        const box = document.getElementById(\"{box_id}\");\n        box.innerHTML = `\n            <strong>Phoenix traces:</strong><br>\n            <a href=\"${{phoenixUrl}}\" target=\"_blank\" rel=\"noopener noreferrer\">\n                Open Phoenix UI\n            </a>\n            <br>\n            <small>${{phoenixUrl}}</small>\n        `;\n    }})();\n    </script>\n    \"\"\"))",
   "outputs": []
  }
 ]
}
