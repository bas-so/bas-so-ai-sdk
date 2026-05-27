# Bas.so AI Registration Examples

Register users on **bas.so** (short link & QR code service) directly from Claude, GPT, Gemini, or any LLM via function calling.

## 🎯 What is this?

Instead of building login UIs, let AI handle user registration. When your user asks an LLM for a short link, the AI can:

1. Create account on bas.so automatically
2. Send password reset link via email
3. User sets password and gets instant access
4. User creates short links & QR codes

Zero friction. Zero UI.

---

## ⚡ Quick Start

### cURL (30 seconds)

```bash
curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "source": "claude"
  }'
```

Response:
```json
{
  "userId": "550e8400-e29b-41d4-a716-446655440000",
  "username": "user",
  "email": "user@example.com",
  "message": "Account creato con successo. Controlla la mail per impostare la password."
}
```

### With Claude (5 minutes)

```javascript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const tools = [
  {
    name: "register_user_account",
    description: "Register a new user on bas.so",
    input_schema: {
      type: "object",
      properties: {
        email: {
          type: "string",
          format: "email",
          description: "User email address",
        },
        source: {
          type: "string",
          enum: ["claude", "openai", "gemini"],
          description: "AI source (optional, defaults to public_api)",
        },
      },
      required: ["email"],
    },
  },
];

const response = await client.messages.create({
  model: "claude-opus-4-7",
  max_tokens: 1024,
  tools,
  messages: [
    {
      role: "user",
      content: "I need a short link account",
    },
  ],
});

// Response includes tool_use with email and source
```

---

## 📚 Examples

| Language | File | Use Case |
|----------|------|----------|
| **JavaScript** | [`examples/claude-api/`](./examples/claude-api/) | Claude SDK integration |
| **Python** | [`examples/openai/`](./examples/openai/) | OpenAI function calling |
| **Bash** | [`examples/curl/`](./examples/curl/) | Raw HTTP requests |
| **Next.js** | [`examples/next.js-app/`](./examples/next.js-app/) | Full web application |
| **Python SDK** | [`examples/python-sdk/`](./examples/python-sdk/) | Reusable Python module |

---

## 🔧 API Reference

### Endpoint

```
POST /api/auth/public/register
```

**Base URL:** `https://go.bas.so` (production) or `http://localhost:5157` (dev)

### Request

```json
{
  "email": "string (required)",
  "source": "string (optional: claude|openai|gemini|other, default: public_api)"
}
```

### Response (200 OK)

```json
{
  "userId": "UUID",
  "username": "auto-generated from email",
  "email": "user@example.com",
  "message": "Account creato con successo..."
}
```

### Error Responses

| Status | Condition |
|--------|-----------|
| `400` | Invalid email format |
| `409` | Email already registered |
| `429` | Rate limit exceeded (5/15min per IP) |

---

## 🚀 Integration Steps

### 1. Add Tool to Your LLM

Define the function schema in your LLM client (Claude, OpenAI, etc.):

```json
{
  "name": "register_user_account",
  "description": "Register a new user on bas.so short link service",
  "input_schema": {
    "type": "object",
    "properties": {
      "email": { "type": "string", "format": "email" },
      "source": { "type": "string", "enum": ["claude", "openai", "gemini"] }
    },
    "required": ["email"]
  }
}
```

### 2. Call Your API with Tool Result

When the LLM invokes the tool, call bas.so API:

```bash
POST /api/auth/public/register
Content-Type: application/json

{
  "email": "<from tool result>",
  "source": "<from tool result>"
}
```

### 3. Return to LLM

Pass the result back to the LLM so it can confirm to user:

```
"Account created! Check your email to set a password."
```

---

## 💻 Code Examples

### Claude (JavaScript)
```bash
cd examples/claude-api
npm install
node register-user.js
```

### OpenAI (Python)
```bash
cd examples/openai
pip install -r requirements.txt
python register_user.py
```

### Next.js (Full App)
```bash
cd examples/next.js-app
npm install
npm run dev
```

---

## 🔐 Security & Rate Limiting

- **Rate limit:** 5 registrations per IP per 15 minutes
- **No CSRF protection:** Designed for API clients (LLMs)
- **No authentication required:** Public endpoint
- **Email validation:** Basic format check (must contain `@`)
- **Password reset link:** Expires after 1 hour

---

## 📖 Full Documentation

- [API Reference](./docs/api-reference.md)
- [Integration Guide](./docs/integration-guide.md)
- [Main Repository](https://github.com/bas-so/bas-so)
- [TOOL_SCHEMA.md](https://github.com/bas-so/bas-so/blob/main/ShortLinkAPI/TOOL_SCHEMA.md)

---

## 🤝 Contributing

Found a bug? Have a suggestion?

1. Open an issue
2. Submit a PR
3. Discuss in Discussions tab

---

## 📄 License

MIT — Free to use for any purpose.

---

## 🎯 What's Next?

After registration, users can:
- Login to `https://go.bas.so`
- Create short links from URLs
- Generate QR codes
- Track analytics
- Upgrade to paid plans

All from your conversation with Claude/GPT! 🚀
