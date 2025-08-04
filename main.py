import os

import webview
from loguru import logger

from python.api.api import Api

# 开发模式：连接 Vite 开发服务器

# url = "http://localhost:5174"

current_dir_abs_path = os.path.abspath(".")
html_path = current_dir_abs_path + "\\web\\dist\\index.html"
# html_path = current_dir_abs_path + "\\index.html"
logger.info(f"当前项目路径: {current_dir_abs_path}")
logger.info(f"当前项目index.html路径: {html_path}")
api = Api()
try:
    window = webview.create_window(
        title="My App",
        url=html_path,
        width=800,
        height=600,
        js_api=api

    )

    webview.start()
except Exception as e:
    logger.error(e)
