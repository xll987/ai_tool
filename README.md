# AI Service (Volcengine/OpenAI Compatible)

这是一个基于 **FastAPI** 和 **OpenAI（兼容火山引擎）** 的示例项目。

> 该项目演示如何：
> - 通过 `.env` 读取 API 密钥
> - 调用多模态（图片+文本）AI 模型
> - 通过 FastAPI 提供简易 HTTP 接口

---

## ✅ 目录结构

- `main.py` - FastAPI 应用入口（对外提供 `/rewrite` 接口）
- `ai_service.py` - AI 调用逻辑（封装了与模型交互的函数）
- `.env` - 存放 `ARK_API_KEY`（API 密钥），不用提交到版本控制
- `requirements.txt` - 所需 Python 依赖

---

## 🔧 环境准备

1. 创建并激活虚拟环境（Windows PowerShell）：

```powershell
python -m venv venv
& venv\Scripts\Activate.ps1
```

2. 安装依赖：

```powershell
pip install -r requirements.txt
```

3. 在项目根目录创建 `.env` 并填入你的火山引擎（Volcengine）API Key：

```text
ARK_API_KEY=你的真实API_KEY
```

> ✅ 关键点：请确保 `.env` 文件仅存在本地，不要上传到 Git 仓库。

---

## ▶️ 运行服务

使用 uvicorn 启动 FastAPI：

```powershell
uvicorn main:app --reload
```

默认会在 `http://127.0.0.1:8000` 运行。

---

## 🧩 API 说明

### POST `/rewrite`
用于将输入文本传给 AI 模型，让它进行改写。

**请求示例**：

```bash
curl -X POST http://127.0.0.1:8000/rewrite \
  -H "Content-Type: application/json" \
  -d '{"text": "我今天很累"}'
```

**返回示例**：

```json
{
  "rewritten_text": "（模型改写后的文本）"
}
```

---

## 🧠 扩展：多模态调用（图片 + 文本）

`ai_service.py` 中包含 `call_ai(image_url, text)` 函数，演示如何向模型发送图片 + 文本查询。

你可以基于该函数扩展其他接口，例如：
- `POST /vision`（图片问答）
- `POST /generate`（内容生成）

---

## 📝 备注

- 如果你的模型或接口有改动（比如模型ID或 endpoint），请修改 `ai_service.py` 中的 `model` 或 `base_url`。
- 推荐在部署前把 `requirements.txt` 再次更新（`pip freeze > requirements.txt`）。

---

祝你开发顺利！🎉
