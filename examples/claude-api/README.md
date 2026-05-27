# Claude API Integration Example

Register bas.so users using Claude AI with function calling.

## Setup

### 1. Install Dependencies

```bash
npm install
```

### 2. Set API Key

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

Or create `.env`:

```bash
ANTHROPIC_API_KEY=sk-ant-...
BASSO_API_URL=https://go.bas.so
```

### 3. Run Example

```bash
npm start
```

Or with auto-reload:

```bash
npm run dev
```

## How It Works

1. **Define Tool** — Tells Claude about `register_user_account` function
2. **Send Message** — User asks Claude to register them
3. **Claude Decides** — Claude decides to call the tool
4. **Execute API** — Script calls bas.so registration API
5. **Return Result** — Script shows Claude the result
6. **Final Response** — Claude confirms with user

## Example Output

```
📌 User request: "I want to create a short link. Can you register me on bas.so?"

🤖 Claude response: tool_use

🔧 Tool called: register_user_account
   Input: { "email": "user@example.com", "source": "claude" }

   ✅ Success: {
     "userId": "...",
     "username": "user",
     "email": "user@example.com",
     "message": "Account creato con successo..."
   }

🤖 Claude response: end_turn

💬 Claude: I've successfully registered you on bas.so!
Your account details:
- Username: user
- Email: user@example.com

Check your email for a link to set your password, then you can login to https://go.bas.so and start creating short links!

✨ Done!
```

## Code Structure

```
register-user.js  — Main script with tool definition and execution loop
```

The script:
- Initializes Anthropic client
- Defines the `register_user_account` tool
- Sends user message to Claude
- Handles tool calls in a loop
- Executes registration API
- Returns result to Claude
- Prints final response

## Customization

### Change the User Message

Edit the example requests in `main()`:

```javascript
// Instead of this...
await registerUserWithClaude(
  "I want to create a short link. Can you register me on bas.so?"
);

// Try this...
await registerUserWithClaude(
  "Please set up a free bas.so account for me with email alice@example.com"
);
```

### Use Different API URL

```bash
export BASSO_API_URL=http://localhost:5157
npm start
```

### Change Model

Edit the `model` parameter:

```javascript
response = await client.messages.create({
  model: "claude-sonnet-4-20250514", // Change here
  // ... rest of request
});
```

## Testing

### Test Basic Registration

```bash
node register-user.js
```

### Test with Custom Email

Edit the example in `main()` to use a specific email, then run.

### Test Error Handling

Try with an invalid email to see error handling:

```javascript
await registerUserWithClaude(
  "Register me with email invalid-email-address"
);
```

## Troubleshooting

**Error: "ANTHROPIC_API_KEY not found"**
- Set your API key: `export ANTHROPIC_API_KEY=sk-ant-...`
- Or add to `.env` file

**Error: "404 Not Found"**
- Check `BASSO_API_URL` is correct
- Verify bas.so API is running
- Default: `http://localhost:5157` (dev) or `https://go.bas.so` (prod)

**Error: "Email already registered"**
- Normal! Use a different email
- Or wait and use the reset password flow

**Claude doesn't call the tool**
- Verify tool schema is valid JSON
- Check tool description is clear
- Some Claude models may not support tools (use Claude 3.5+)

## Next Steps

- See [Integration Guide](../../docs/integration-guide.md) for advanced patterns
- Check [API Reference](../../docs/api-reference.md) for full API details
- Try [OpenAI example](../openai/) for GPT integration
- Use [cURL examples](../curl/) for raw HTTP testing

## Dependencies

- `@anthropic-ai/sdk` — Claude API client
- Node.js 18+

## License

MIT
