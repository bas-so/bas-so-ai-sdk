# OpenAI Integration Example

Register bas.so users using OpenAI GPT with function calling.

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set API Key

```bash
export OPENAI_API_KEY=sk-...
```

Or create `.env`:

```bash
OPENAI_API_KEY=sk-...
BASSO_API_URL=https://go.bas.so
```

### 3. Run Example

```bash
python register_user.py
```

Or with a specific email:

```bash
python register_user.py --email user@example.com
```

Or with a custom request:

```bash
python register_user.py "I need a bas.so account for my business"
```

## How It Works

1. **Define Tool** — Tells GPT about `register_user_account` function
2. **Send Message** — User asks GPT to register them
3. **GPT Decides** — GPT decides to call the tool
4. **Execute API** — Script calls bas.so registration API
5. **Return Result** — Script shows GPT the result
6. **Final Response** — GPT confirms with user

## Example Output

```
📌 User: I need a short link account. Can you register me on bas.so?

🤖 GPT response (stop_reason: tool_calls)

🔧 Tool called: register_user_account
   Input: {
     "email": "user@example.com",
     "source": "openai"
   }
   ✅ Success: {
     "userId": "...",
     "username": "user",
     "email": "user@example.com",
     "message": "Account creato con successo..."
   }

🤖 GPT response (stop_reason: end_turn)

💬 GPT: Great! I've successfully registered your account on bas.so!

Account details:
- Username: user
- Email: user@example.com

Check your email for a password reset link to complete setup.

✨ Done!
```

## Code Structure

```
register_user.py  — Main script with tool definition and execution loop
requirements.txt  — Python dependencies
```

The script:
- Initializes OpenAI client
- Defines the `register_user_account` tool
- Sends user message to GPT
- Handles tool calls in a loop
- Executes registration API
- Returns result to GPT
- Prints final response

## Usage Modes

### Conversational

Let GPT handle the conversation:

```bash
python register_user.py "I want a short link service"
```

### Direct Email

Skip the conversation, just register:

```bash
python register_user.py --email john@example.com
```

### Default Message

Use the built-in default message:

```bash
python register_user.py
```

## Customization

### Change the Model

Edit the model in `register_with_gpt()`:

```python
response = client.chat.completions.create(
    model="gpt-4-turbo",  # Change here
    # ... rest of request
)
```

Available models:
- `gpt-4-turbo` — Most capable
- `gpt-4` — Standard GPT-4
- `gpt-3.5-turbo` — Faster, cheaper

### Use Different API URL

```bash
export BASSO_API_URL=http://localhost:5157
python register_user.py
```

### Customize Tool Definition

Edit the `tools` list in `register_user.py` to add/modify fields.

## Testing

### Test Basic Registration

```bash
python register_user.py
```

### Test with Specific Email

```bash
python register_user.py --email test@example.com
```

### Test Conversation

```bash
python register_user.py "Can you help me set up an account on bas.so?"
```

### Test Error Handling

Try with an invalid email:

```bash
python register_user.py --email invalid-email
```

## Troubleshooting

**Error: "OpenAI API key not found"**
- Set your API key: `export OPENAI_API_KEY=sk-...`
- Or create `.env` file with the key

**Error: "404 Not Found" when calling bas.so API**
- Check `BASSO_API_URL` environment variable
- Verify bas.so API is running
- Default: `http://localhost:5157` (dev) or `https://go.bas.so` (prod)

**Error: "Email already registered"**
- Normal! Use a different email
- Or use the password reset flow

**GPT doesn't call the tool**
- Check your OpenAI account has function calling enabled
- Verify tool definition is valid JSON
- Some older models don't support function calling

**Rate limit error**
- Wait a bit and retry
- Check your OpenAI API quota
- Consider upgrading your OpenAI account

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenAI API key | Required |
| `BASSO_API_URL` | Bas.so API endpoint | `http://localhost:5157` |

## Dependencies

- `openai>=1.50.0` — OpenAI API client
- `requests>=2.31.0` — HTTP client
- Python 3.8+

## Next Steps

- See [Integration Guide](../../docs/integration-guide.md) for advanced patterns
- Check [API Reference](../../docs/api-reference.md) for full API details
- Try [Claude example](../claude-api/) for Anthropic integration
- Use [cURL examples](../curl/) for raw HTTP testing

## License

MIT
