# Integration Guide

Step-by-step guide to integrate bas.so registration with Claude, OpenAI, or other LLMs.

## Table of Contents

1. [Claude Integration](#claude-integration)
2. [OpenAI Integration](#openai-integration)
3. [Generic LLM Integration](#generic-llm-integration)
4. [Error Handling](#error-handling)
5. [Testing](#testing)

---

## Claude Integration

### Step 1: Define the Tool

```javascript
const tools = [
  {
    name: "register_user_account",
    description:
      "Register a new user on bas.so short link & QR code service",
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
```

### Step 2: Handle Tool Calls

When Claude decides to use the tool:

```javascript
const response = await client.messages.create({
  model: "claude-opus-4-7",
  max_tokens: 1024,
  tools,
  messages: [
    {
      role: "user",
      content: "Can you register me on bas.so?",
    },
  ],
});

// Check if Claude wants to use a tool
if (response.stop_reason === "tool_use") {
  const toolUse = response.content.find((b) => b.type === "tool_use");

  // Execute the tool
  const result = await registerUserOnBasso(
    toolUse.input.email,
    toolUse.input.source
  );

  // Continue conversation with result
  const finalResponse = await client.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 1024,
    tools,
    messages: [
      ...previousMessages,
      { role: "assistant", content: response.content },
      {
        role: "user",
        content: [
          {
            type: "tool_result",
            tool_use_id: toolUse.id,
            content: JSON.stringify(result),
          },
        ],
      },
    ],
  });
}
```

### Step 3: Execute the API Call

```javascript
async function registerUserOnBasso(email, source = "claude") {
  const response = await fetch("https://go.bas.so/api/auth/public/register", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      email,
      source,
    }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(`Registration failed: ${error.message}`);
  }

  return await response.json();
}
```

### Full Example

See [`examples/claude-api/register-user.js`](../examples/claude-api/register-user.js)

---

## OpenAI Integration

### Step 1: Define the Tool

```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "register_user_account",
            "description": "Register a new user on bas.so",
            "parameters": {
                "type": "object",
                "properties": {
                    "email": {
                        "type": "string",
                        "format": "email",
                        "description": "User email",
                    },
                    "source": {
                        "type": "string",
                        "enum": ["claude", "openai", "gemini"],
                        "description": "AI source",
                    },
                },
                "required": ["email"],
            },
        },
    }
]
```

### Step 2: Handle Tool Calls

```python
import json
import requests

def register_user_on_basso(email: str, source: str = "openai") -> dict:
    response = requests.post(
        "https://go.bas.so/api/auth/public/register",
        json={"email": email, "source": source},
        headers={"Content-Type": "application/json"},
    )
    
    if response.status_code != 200:
        error = response.json()
        raise Exception(f"Registration failed: {error['message']}")
    
    return response.json()

def register_with_gpt(user_message: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4-turbo",
        messages=[{"role": "user", "content": user_message}],
        tools=tools,
        tool_choice="auto",
    )
    
    # Handle tool calls
    while response.choices[0].finish_reason == "tool_calls":
        for tool_call in response.choices[0].message.tool_calls:
            if tool_call.function.name == "register_user_account":
                args = json.loads(tool_call.function.arguments)
                result = register_user_on_basso(args["email"], args.get("source", "openai"))
                
                # Continue with result...
```

### Full Example

See [`examples/openai/register_user.py`](../examples/openai/register_user.py)

---

## Generic LLM Integration

### Universal Flow

Most LLMs follow this pattern:

```
1. Define tool/function with name, description, parameters
2. Send user message + tools to LLM
3. LLM decides if it needs to use a tool
4. Extract tool input from LLM response
5. Execute HTTP call to bas.so API
6. Send result back to LLM
7. LLM generates final response
```

### Pseudo-code

```
function registerWithLLM(userMessage, llmClient):
  tools = [
    {
      name: "register_user_account",
      description: "Register user on bas.so",
      parameters: {
        email: {type: "string"},
        source: {type: "string"}
      }
    }
  ]
  
  response = llmClient.chat(
    messages=[{role: "user", content: userMessage}],
    tools=tools
  )
  
  while response.stopReason == "tool_use":
    toolCall = response.getToolCall("register_user_account")
    
    result = http.POST(
      "https://go.bas.so/api/auth/public/register",
      body={
        email: toolCall.input.email,
        source: toolCall.input.source
      }
    )
    
    response = llmClient.chat(
      messages=[...previous, response, {role: "tool", content: result}],
      tools=tools
    )
  
  return response.getFinalText()
```

---

## Error Handling

### Expected Errors

| HTTP Status | Condition | Solution |
|-------------|-----------|----------|
| 400 | Invalid email | Validate email format before sending |
| 409 | Email already registered | Suggest user login instead of register |
| 429 | Rate limited | Retry after displayed delay |

### Example Error Handling

```javascript
async function safeRegister(email, source) {
  try {
    const response = await fetch(
      "https://go.bas.so/api/auth/public/register",
      {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, source }),
      }
    );

    const data = await response.json();

    switch (response.status) {
      case 200:
        return { success: true, data };

      case 400:
        return {
          success: false,
          error: "Invalid email. Please check and try again.",
        };

      case 409:
        return {
          success: false,
          error:
            "This email is already registered. Please login instead.",
        };

      case 429:
        return {
          success: false,
          error: `Too many requests. ${data.message}`,
        };

      default:
        return { success: false, error: "Unknown error" };
    }
  } catch (error) {
    return {
      success: false,
      error: `Network error: ${error.message}`,
    };
  }
}
```

---

## Testing

### Test Cases to Implement

```javascript
describe("bas.so Registration", () => {
  test("should register valid email", async () => {
    const result = await register("test@example.com", "claude");
    expect(result.userId).toBeDefined();
    expect(result.username).toBeDefined();
  });

  test("should reject invalid email", async () => {
    expect(() => register("notanemail", "claude")).toThrow();
  });

  test("should reject duplicate email", async () => {
    await register("dup@example.com", "claude");
    expect(() => register("dup@example.com", "claude")).toThrow(409);
  });

  test("should respect rate limit", async () => {
    // Try to register 6 emails from same IP in quick succession
    for (let i = 1; i <= 6; i++) {
      if (i <= 5) {
        expect(() =>
          register(`user${i}@example.com`, "claude")
        ).not.toThrow();
      } else {
        expect(() => register(`user${i}@example.com`, "claude")).toThrow(429);
      }
    }
  });
});
```

### Manual Testing

```bash
# Test with cURL
./examples/curl/register.sh test@example.com claude

# Test with Claude
cd examples/claude-api && npm install && node register-user.js

# Test with OpenAI
cd examples/openai && pip install -r requirements.txt && python register_user.py
```

---

## Deployment Checklist

- [ ] Add tool definition to your LLM setup
- [ ] Implement tool execution (HTTP POST to API)
- [ ] Add error handling for all 4xx and 5xx responses
- [ ] Test with real LLM (Claude/GPT)
- [ ] Test email delivery (check spam folder)
- [ ] Set environment variables (`ANTHROPIC_API_KEY`, `OPENAI_API_KEY`)
- [ ] Set `BASSO_API_URL` for your environment
- [ ] Monitor registration activity
- [ ] Set up alerts for rate limiting

---

## Best Practices

### 1. Validate Email Before Sending

```javascript
function isValidEmail(email) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}
```

### 2. Handle All Error Cases

```javascript
const status = response.status;
if (status === 200) {
  // Success
} else if (status === 400) {
  // Invalid email
} else if (status === 409) {
  // Already registered
} else if (status === 429) {
  // Rate limited
} else {
  // Unknown error
}
```

### 3. Provide Clear Feedback

```
User: "I need a short link account"

Claude: "I'll help you create a bas.so account. What's your email?"

User: "john@example.com"

Claude: "Perfect! I've registered your account:
- Username: john
- Email: john@example.com

Check your email for a link to set your password. 
Then you can login at https://go.bas.so and start creating short links!"
```

### 4. Track Registration Source

Always include the `source` parameter to identify which AI service created the account:

```javascript
{
  email: userEmail,
  source: "claude", // or "openai", "gemini", etc.
}
```

### 5. Don't Repeat Registration

Check if user already exists before attempting registration:

```javascript
// If previous registration failed due to already registered,
// suggest login instead of retrying
```

---

## Monitoring & Analytics

### Metrics to Track

- Total registrations per day
- Registrations by source (claude, openai, etc.)
- Registration success rate
- Rate limit hit frequency
- Average response time

### Example Logging

```javascript
function logRegistration(email, source, success, statusCode) {
  console.log({
    timestamp: new Date().toISOString(),
    email,
    source,
    success,
    statusCode,
    endpoint: "POST /api/auth/public/register",
  });
}
```

---

## Support & Troubleshooting

### Common Issues

**Email not received?**
- Check spam folder
- Verify email address was correct
- Check SMTP configuration in bas.so admin

**Rate limit too strict?**
- Default is 5 per IP per 15 minutes
- Contact bas.so support to discuss higher limits

**Username collision?**
- System auto-appends numeric suffix (john, john1, john2...)
- This is automatic and transparent

**Tool not being called?**
- Verify tool schema is valid JSON
- Check LLM model supports function calling
- Provide clear description of what the tool does

### Debug Checklist

- [ ] API endpoint URL is correct
- [ ] Email format is valid
- [ ] Request headers include `Content-Type: application/json`
- [ ] Response status code matches expectation
- [ ] Error message is helpful for user
- [ ] LLM tool definition matches API schema

---

## Next Steps

1. Choose your integration (Claude, OpenAI, or generic)
2. Follow the step-by-step guide above
3. Test with provided examples
4. Deploy to production
5. Monitor registrations and errors

For help, check the [main README](../README.md) or open an issue on GitHub.
