# cURL Examples — Raw HTTP Requests

Simple bash scripts to test the bas.so registration API directly.

## Quick Start

### Register a user

```bash
./register.sh user@example.com claude
```

Or without arguments (uses defaults):

```bash
./register.sh
```

### Test complete flow

Registers user and shows next steps:

```bash
./test-flow.sh
```

---

## Manual cURL

### Registration

```bash
curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "source": "claude"
  }'
```

### Response (200 OK)

```json
{
  "userId": "550e8400-e29b-41d4-a716-446655440000",
  "username": "user",
  "email": "user@example.com",
  "message": "Account creato con successo. Controlla la mail per impostare la password."
}
```

### Test with local dev server

```bash
BASSO_API_URL=http://localhost:5157 ./register.sh test@local.dev
```

---

## Requirements

- `curl` (standard on macOS/Linux)
- `jq` (optional, for pretty-printing JSON)

Install jq:

```bash
# macOS
brew install jq

# Ubuntu/Debian
sudo apt-get install jq

# Windows (if using WSL)
sudo apt-get install jq
```

---

## Error Handling

### Email already registered

```bash
curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{"email":"exists@example.com"}'
```

Response (409 Conflict):

```json
{
  "message": "Email già registrata."
}
```

### Invalid email

```bash
curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{"email":"notanemail"}'
```

Response (400 Bad Request):

```json
{
  "message": "Email non valida."
}
```

### Rate limited

```bash
# Make 6 requests in rapid succession from same IP
for i in {1..6}; do
  curl -X POST https://go.bas.so/api/auth/public/register \
    -H "Content-Type: application/json" \
    -d "{\"email\":\"user$i@example.com\"}"
done
```

Response (429 Too Many Requests):

```json
{
  "message": "Troppi tentativi. Riprova tra 15 minuti."
}
```

---

## Environment Variables

Control API URL and defaults:

```bash
# Use local dev server
export BASSO_API_URL=http://localhost:5157
./register.sh

# Use staging
export BASSO_API_URL=https://staging.go.bas.so
./register.sh

# Use production (default)
export BASSO_API_URL=https://go.bas.so
./register.sh
```

---

## Tips

### Parse JSON responses in bash

```bash
email="user@example.com"
response=$(curl -s -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$email\"}")

username=$(echo "$response" | jq -r '.username')
user_id=$(echo "$response" | jq -r '.userId')

echo "Created user: $username (ID: $user_id)"
```

### Test in a loop

```bash
for i in {1..5}; do
  email="user$i@example.com"
  echo "Registering $email..."
  ./register.sh "$email"
  sleep 1
done
```

### Extract and use reset token

```bash
# In a real scenario, you'd get the reset token from email
# For testing, the API returns userId which is useful for tracking

curl -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}' | jq '.userId'
```

---

## Integration Example

Use in your deployment or automation scripts:

```bash
#!/bin/bash
# Create a bas.so account as part of onboarding

EMAIL=$1
if [ -z "$EMAIL" ]; then
  echo "Usage: onboard.sh <email>"
  exit 1
fi

echo "Onboarding $EMAIL..."

# Register on bas.so
response=$(curl -s -X POST https://go.bas.so/api/auth/public/register \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"$EMAIL\",\"source\":\"automation\"}")

if echo "$response" | jq -e '.userId' > /dev/null; then
  echo "✅ Bas.so account created: $(echo "$response" | jq -r '.username')"
  # Continue with other onboarding steps...
else
  echo "❌ Failed to create bas.so account:"
  echo "$response" | jq .
  exit 1
fi
```

---

## Next Steps

- Check the [main README](../../README.md) for integration examples
- See [Claude API example](../claude-api/) for AI-powered registration
- See [OpenAI example](../openai/) for GPT integration
