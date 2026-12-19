from agent import agent

question = "Which online betting platform provides a welcome bonus of up to $1000 in bonus bets for new customers' first losses, runs NBA betting promotions, and is anticipated to extend the same sign-up offer to new users in Vermont, as reported by both CBSSports.com and Sporting News?"

response = agent.invoke({
    "messages": [
        {"role": "user", "content": question}
    ]
})

# print(response["messages"][-1].content)

tool_call_count = 0

for message in response["messages"]:

    if message.type == "ai" and message.tool_calls:
        for call in message.tool_calls:
            tool_call_count += 1
            print(f"\nTool Call #{tool_call_count}")
            print("Query:", call["args"]["query"])

    elif message.type == "tool":
        passage_count = message.content.count("Title:")
        print("Passages retrieved:", passage_count)
        print(message.content)

    elif message.type == "ai" and message.content:
        content = message.content

        if isinstance(content, list):
            content = "\n".join(
                block["text"]
                for block in content
                if isinstance(block, dict) and block.get("type") == "text"
            )

        if content:
            print("\nFinal Answer:")
            print(content)

print("\nTotal Tool Calls:", tool_call_count)