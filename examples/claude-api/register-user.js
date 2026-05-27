import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic({
  apiKey: process.env.ANTHROPIC_API_KEY,
});

const BASSO_API_URL = process.env.BASSO_API_URL || "http://localhost:5157";

// Define the tool for registering users
const tools = [
  {
    name: "register_user_account",
    description:
      "Register a new user on bas.so short link & QR code service. Returns user ID, username, and email.",
    input_schema: {
      type: "object",
      properties: {
        email: {
          type: "string",
          format: "email",
          description: "Email address of the new user",
        },
        source: {
          type: "string",
          enum: ["claude", "openai", "gemini", "other"],
          description:
            "Name of the AI model registering the user (optional, defaults to public_api)",
        },
      },
      required: ["email"],
    },
  },
];

// Function to register user via bas.so API
async function registerUserOnBasso(email, source = "claude") {
  const response = await fetch(`${BASSO_API_URL}/api/auth/public/register`, {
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

// Main function: interact with Claude and handle tool calls
async function registerUserWithClaude(userRequest) {
  console.log(`\n📌 User request: "${userRequest}"\n`);

  const messages = [
    {
      role: "user",
      content: userRequest,
    },
  ];

  // Call Claude with tools
  let response = await client.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 1024,
    tools,
    messages,
  });

  console.log("🤖 Claude response:", response.stop_reason);

  // Handle tool use in a loop (Claude might use tools multiple times)
  while (response.stop_reason === "tool_use") {
    const toolUseBlock = response.content.find((b) => b.type === "tool_use");

    if (!toolUseBlock) break;

    console.log(`\n🔧 Tool called: ${toolUseBlock.name}`);
    console.log("   Input:", JSON.stringify(toolUseBlock.input, null, 2));

    let toolResult;
    try {
      // Execute the tool (register user)
      toolResult = await registerUserOnBasso(
        toolUseBlock.input.email,
        toolUseBlock.input.source
      );
      console.log("   ✅ Success:", JSON.stringify(toolResult, null, 2));
    } catch (error) {
      toolResult = {
        error: error.message,
      };
      console.log("   ❌ Error:", error.message);
    }

    // Continue conversation with tool result
    messages.push({
      role: "assistant",
      content: response.content,
    });

    messages.push({
      role: "user",
      content: [
        {
          type: "tool_result",
          tool_use_id: toolUseBlock.id,
          content: JSON.stringify(toolResult),
        },
      ],
    });

    // Get Claude's response after tool execution
    response = await client.messages.create({
      model: "claude-opus-4-7",
      max_tokens: 1024,
      tools,
      messages,
    });

    console.log("🤖 Claude response:", response.stop_reason);
  }

  // Extract final text response
  const finalResponse = response.content
    .filter((b) => b.type === "text")
    .map((b) => b.text)
    .join("\n");

  console.log("\n💬 Claude:", finalResponse);
  console.log("\n✨ Done!\n");

  return finalResponse;
}

// Run example
async function main() {
  try {
    // Example 1: Simple registration request
    await registerUserWithClaude(
      "I want to create a short link. Can you register me on bas.so?"
    );

    // Example 2: With specific email
    await registerUserWithClaude(
      "Please create an account for john@example.com on bas.so and tell me the username"
    );
  } catch (error) {
    console.error("❌ Error:", error.message);
    process.exit(1);
  }
}

main();
