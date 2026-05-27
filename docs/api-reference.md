# API Reference

Complete documentation for the bas.so registration API.

## Endpoint

```
POST /api/auth/public/register
```

**Base URL:** `https://go.bas.so` (production)

## Headers

```
Content-Type: application/json
```

## Request Body

```json
{
  "email": "string (required)",
  "source": "string (optional)"
}
```

### Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `email` | string | ✅ | Valid email address. Must contain `@`. |
| `source` | string | ❌ | Name of the AI source. One of: `claude`, `openai`, `gemini`, `other`. Default: `public_api` |

## Responses

### 200 OK — Success

User account created successfully.

```json
{
  "userId": "550e8400-e29b-41d4-a716-446655440000",
  "username": "john_doe",
  "email": "john@example.com",
  "message": "Account creato con successo. Controlla la mail per impostare la password."
}
```

| Field | Type | Description |
|-------|------|-------------|
| `userId` | UUID | Unique identifier for the created user |
| `username` | string | Auto-generated username from email |
| `email` | string | User's email address |
| `message` | string | Confirmation message (in Italian) |

### 400 Bad Request

Email format is invalid or missing.

```json
{
  "message": "Email non valida."
}
```

### 409 Conflict

Email is already registered.

```json
{
  "message": "Email già registrata."
}
```

### 429 Too Many Requests

Rate limit exceeded. Maximum 5 registrations per IP per 15 minutes.

```json
{
  "message": "Troppi tentativi. Riprova tra X minuti."
}
```

---

## Usage Examples

### JavaScript

```javascript
const response = await fetch("https://go.bas.so/api/auth/public/register", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    email: "user@example.com",
    source: "claude",
  }),
});

const data = await response.json();
console.log(data);
```

### Python

```python
import requests

response = requests.post(
    "https://go.bas.so/api/auth/public/register",
    json={
        "email": "user@example.com",
        "source": "openai",
    },
    headers={"Content-Type": "application/json"},
)

print(response.json())
```

### cURL

```bash
curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "source": "gemini"
  }'
```

### TypeScript

```typescript
interface RegisterRequest {
  email: string;
  source?: "claude" | "openai" | "gemini" | "other";
}

interface RegisterResponse {
  userId: string;
  username: string;
  email: string;
  message: string;
}

async function registerUser(
  email: string,
  source: string = "public_api"
): Promise<RegisterResponse> {
  const response = await fetch("https://go.bas.so/api/auth/public/register", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, source }),
  });

  if (!response.ok) {
    throw new Error(`Registration failed: ${response.statusText}`);
  }

  return response.json();
}
```

---

## Username Generation

Usernames are auto-generated from the email address:

| Email | Generated Username |
|-------|-------------------|
| `john@example.com` | `john` |
| `alice.smith@company.org` | `alice.smith` |
| `bob+tag@domain.io` | `bob+tag` |

If the username is already taken, a numeric suffix is appended:

| Email | Generated Username |
|-------|-------------------|
| `john@example.com` (taken) | `john1` |
| `john@example.com` (both taken) | `john2` |

---

## Rate Limiting

**Limit:** 5 registrations per IP per 15 minutes

**Sliding window:** The 15-minute window resets after the oldest request in the current window

**Response:** `429 Too Many Requests` with retry information

```json
{
  "message": "Troppi tentativi. Riprova tra 5 minuti."
}
```

---

## User Experience After Registration

1. **Email sent** — User receives welcome email at registered address
2. **Link provided** — Email contains password reset link (expires in 1 hour)
3. **User action** — User clicks link and sets their password
4. **Dashboard access** — User can login to `https://go.bas.so`
5. **Features unlocked** — User can create short links, QR codes, etc.

**Plan:** All new accounts start with the **Free** plan

---

## Data Retention

- **Account data:** Retained indefinitely
- **Reset tokens:** Expire after 1 hour
- **Activity logs:** Tracked with source field (registered_via)
- **GDPR:** User can request deletion via support

---

## Error Handling Best Practices

### Check for specific errors

```javascript
async function registerUser(email) {
  try {
    const response = await fetch(
      "https://go.bas.so/api/auth/public/register",
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, source: "my_app" }),
      }
    );

    if (response.status === 409) {
      console.log("Email already registered");
      return null;
    }

    if (response.status === 429) {
      const data = await response.json();
      console.log("Rate limited:", data.message);
      return null;
    }

    if (response.status === 400) {
      console.log("Invalid email format");
      return null;
    }

    const data = await response.json();
    return data;
  } catch (error) {
    console.error("Network error:", error);
    return null;
  }
}
```

---

## Webhook Notifications (Future)

Currently, no webhooks are provided. You can track registrations by:

1. Storing the returned `userId`
2. Using activity logs in bas.so dashboard
3. Checking the `registered_via` column in the database

---

## Security Notes

- ✅ **No authentication required** — This endpoint is public (designed for LLMs)
- ✅ **No CSRF protection** — API clients don't need it
- ✅ **Rate limited** — Per IP to prevent abuse
- ✅ **Email validated** — Basic format check
- ✅ **Password not required** — Sent securely via email link
- ✅ **HTTPS enforced** — Use https:// in production

---

## FAQ

### Can I bulk register users?

Yes, but respect the rate limit (5 per IP per 15 minutes). Use different IPs or proxy servers for higher throughput.

### What happens if email is invalid?

The API returns `400 Bad Request` with message `"Email non valida."`

### How long is the password reset link valid?

**1 hour** from the time of registration.

### Can I customize the welcome email?

Not yet. Welcome emails are sent by bas.so with a standard template.

### What plan do new users get?

All new registrations default to the **Free** plan.

### Can I auto-login the user after registration?

No, users must set their password first via email link. This is intentional for security.

### How do I track which AI service registered a user?

Check the `source` parameter and the `registered_via` column in the database. Activity logs also track `register_ai:<source>` events.

---

## Support

For issues or questions:

- 📖 See [Integration Guide](./integration-guide.md)
- 🐛 Report bugs on [GitHub Issues](https://github.com/bas-so/bas-so/issues)
- 💬 Join discussions on [GitHub Discussions](https://github.com/bas-so/bas-so/discussions)
