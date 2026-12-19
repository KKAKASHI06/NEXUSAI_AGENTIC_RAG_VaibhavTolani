import sys
import os
import re

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st
from agent import agent


def extract_text(content):
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "\n".join(
            block["text"]
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )

    return str(content)


def split_passages(content):
    passages = re.split(r"(?m)(?=^Title: )", content)

    return [
        passage.strip()
        for passage in passages
        if passage.strip() and passage.strip().startswith("Title:")
    ]


def get_passage_details(passage):
    details = {
        "title": "Unknown",
        "source": "Unknown",
        "url": "",
        "content": ""
    }

    for line in passage.splitlines():
        if line.startswith("Title:"):
            details["title"] = line.replace("Title:", "", 1).strip()

        elif line.startswith("Source:"):
            details["source"] = line.replace("Source:", "", 1).strip()

        elif line.startswith("URL:"):
            details["url"] = line.replace("URL:", "", 1).strip()

    if "Content:" in passage:
        details["content"] = passage.split("Content:", 1)[1].strip()

    return details


st.set_page_config(
    page_title="NexusAI Research Assistant",
    page_icon="🔍",
    layout="wide"
)

st.title("NexusAI Research Assistant")

st.write(
    "Enter a question and let NexusAI search the document collection "
    "to find relevant information and supporting evidence."
)

question = st.text_area(
    "Your question",
    placeholder="Enter your question here..."
)

if "response" not in st.session_state:
    st.session_state.response = None

if st.button("Investigate"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Searching documents..."):

            try:
                st.session_state.response = agent.invoke({
                    "messages": [
                        {"role": "user", "content": question}
                    ]
                })

            except Exception as e:
                st.session_state.response = None
                st.error(f"Something went wrong: {e}")


if st.session_state.response:

    messages = st.session_state.response["messages"]

    search_runs = []
    runs_by_id = {}

    for message in messages:

        if message.type == "ai" and message.tool_calls:

            for call in message.tool_calls:

                run = {
                    "query": call["args"].get("query", ""),
                    "passages": [],
                    "result_received": False
                }

                search_runs.append(run)

                if call.get("id"):
                    runs_by_id[call["id"]] = run

        elif message.type == "tool":

            tool_result = extract_text(message.content)
            passages = split_passages(tool_result)

            tool_call_id = getattr(message, "tool_call_id", None)

            if tool_call_id in runs_by_id:
                run = runs_by_id[tool_call_id]

            else:
                run = next(
                    (
                        item for item in search_runs
                        if not item["result_received"]
                    ),
                    None
                )

            if run is not None:
                run["passages"].extend(passages)
                run["result_received"] = True

    final_answer = ""

    for message in reversed(messages):

        if message.type == "ai" and not message.tool_calls and message.content:
            final_answer = extract_text(message.content)
            break

    st.subheader("Answer")
    st.write(final_answer)

    total_passages = sum(
        len(run["passages"])
        for run in search_runs
    )

    st.subheader("Search Details")

    col1, col2 = st.columns(2)

    col1.metric("Searches Made", len(search_runs))
    col2.metric("Passages Found", total_passages)

    st.subheader("Retrieved Evidence")

    for i, run in enumerate(search_runs, start=1):

        query = run["query"]
        passages = run["passages"]

        with st.expander(f"Search {i}: {query}"):

            st.write(f"Passages found: {len(passages)}")

            if not passages:
                st.info("No passages were returned.")

            for j, passage in enumerate(passages, start=1):

                details = get_passage_details(passage)

                with st.expander(f"Passage {j}: {details['title']}"):

                    st.write("**Title:**", details["title"])
                    st.write("**Source:**", details["source"])

                    if details["url"]:
                        st.markdown(
                            f"**URL:** [{details['url']}]({details['url']})"
                        )

                    st.write("**Content:**")
                    st.write(details["content"])