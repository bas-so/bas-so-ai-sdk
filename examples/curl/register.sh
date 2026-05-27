#!/bin/bash
# Register a new user on bas.so via API

# Configuration
API_URL="${BASSO_API_URL:-https://go.bas.so}"
EMAIL="${1:-user@example.com}"
SOURCE="${2:-curl}"

echo "📧 Registering user on bas.so..."
echo "   API: $API_URL"
echo "   Email: $EMAIL"
echo "   Source: $SOURCE"
echo ""

# Call the API
response=$(curl -s -X POST "$API_URL/api/auth/public/register" \
  -H "Content-Type: application/json" \
  -d "{
    \"email\": \"$EMAIL\",
    \"source\": \"$SOURCE\"
  }")

# Pretty print response
echo "Response:"
echo "$response" | jq . 2>/dev/null || echo "$response"
