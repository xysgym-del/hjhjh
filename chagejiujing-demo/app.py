import os
import json
from flask import Flask, request, jsonify, send_from_directory
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__, static_folder="public", static_url_path="")

ARK_API_URL = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
ARK_API_KEY = os.getenv("ARK_API_KEY", "")
DEFAULT_MODEL = os.getenv("ARK_MODEL", "doubao-seed-1-6-250615")


@app.route("/")
def index():
	return send_from_directory(app.static_folder, "index.html")


@app.route("/api/check", methods=["POST"]) 
def check_claim():
	if not ARK_API_KEY:
		return jsonify({"error": "ARK_API_KEY 未配置"}), 500

	data = request.get_json(silent=True) or {}
	text = data.get("text", "").strip()
	image_url = data.get("image_url")
	if not text and not image_url:
		return jsonify({"error": "请输入要核查的文本或提供图片URL"}), 400

	messages = [
		{
			"role": "system",
			"content": [
				{"type": "text", "text": "你是事实核查助手。请基于可靠证据判断主张真伪，给出：结论(真实/部分真实/虚假/无法证伪)、可信度(0-100)、三条证据要点与来源。"}
			]
		}
	]

	user_content = []
	if image_url:
		user_content.append({"type": "image_url", "image_url": {"url": image_url}})
	if text:
		user_content.append({"type": "text", "text": text})

	messages.append({"role": "user", "content": user_content})

	payload = {
		"model": DEFAULT_MODEL,
		"messages": messages
	}

	headers = {
		"Content-Type": "application/json",
		"Authorization": f"Bearer {ARK_API_KEY}"
	}

	try:
		resp = requests.post(ARK_API_URL, headers=headers, data=json.dumps(payload), timeout=30)
		resp.raise_for_status()
		raw = resp.json()
		return jsonify({"ok": True, "raw": raw})
	except requests.HTTPError as e:
		return jsonify({"error": "上游API错误", "detail": str(e), "body": getattr(e.response, 'text', '')}), 502
	except Exception as e:
		return jsonify({"error": "服务异常", "detail": str(e)}), 500


if __name__ == "__main__":
	port = int(os.getenv("PORT", "5173"))
	app.run(host="0.0.0.0", port=port, debug=True)
