#!/bin/bash
# Complete test flow: register user, then show next steps

set -e

API_URL="${BASSO_API_URL:-https://go.bas.so}"
EMAIL="${1:-test_$(date +%s)@example.com}"

echo "🔄 Bas.so AI Registration - Complete Test Flow"
echo "=============================================="
echo ""

# Step 1: Register
echo "Step 1️⃣ : Registering user..."
response=$(curl -s -X POST "$API_URL/api/auth/public/register" \
  -H "Content-Type: application/json" \
  -d "{
    \"email\": \"$EMAIL\",
    \"source\": \"curl-test\"
  }")

echo "Response:"
echo "$response" | jq . 2>/dev/null || echo "$response"
echo ""

# Extract values from response
username=$(echo "$response" | jq -r '.username // empty' 2>/dev/null)
user_id=$(echo "$response" | jq -r '.userId // empty' 2>/dev/null)

if [ -z "$username" ]; then
  echo "❌ Registration failed!"
  exit 1
fi

echo "✅ Registration successful!"
echo "   Username: $username"
echo "   User ID: $user_id"
echo "   Email: $EMAIL"
echo ""

# Step 2: Next steps
echo "Step 2️⃣: Next steps for the user:"
echo "---"
echo "1. Check your email at: $EMAIL"
echo "2. Click the password reset link"
echo "3. Set your password"
echo "4. Login at: https://go.bas.so"
echo "5. Create short links & QR codes!"
echo ""

# Step 3: Info about rate limiting
echo "Step 3️⃣: API Limits"
echo "---"
echo "⏱️  Rate limit: 5 registrations per IP per 15 minutes"
echo "🔐 Plan: Free (default for all new users)"
echo "📊 Source tracked as: curl-test"
echo ""

echo "✨ Test complete!"
