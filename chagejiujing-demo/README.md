# 查个究竟 · 事实核查 Demo

一个最小可运行的移动端 Demo（网页形式）对接 Ark Chat Completions API：
- 前端：`public/index.html`
- 后端：Flask `/api/check` 转发你的输入到 Ark 模型（可文本+图片URL）。

## 快速开始

1) 创建配置文件

```bash
cp .env.example .env
# 将你的 API Key 写入 .env：
# ARK_API_KEY=e4bf412b-c0cb-4c86-b51c-a5a07f29d2b8
```

2) 启动服务

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt || pip install flask requests python-dotenv
python app.py
```

访问：`http://localhost:5173`

## API 行为
- 请求：`POST /api/check`，JSON：`{ text?: string, image_url?: string }`
- 响应：`{ ok: true, raw: Ark原始返回 }` 或 `{ error, detail }`

## 注意
- 本 Demo 返回 Ark 原始 `choices[0].message.content` 文本片段，便于你自定义展示为“结论/可信度/证据要点”。
- 若要部署为移动端 App，可将此后端作为 BFF，前端换为 Flutter/React Native 即可。
