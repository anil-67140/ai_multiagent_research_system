from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain


def extract_text(message_content) -> str:
    """Gemini sometimes returns content as a list of blocks like
    [{'type': 'text', 'text': '...'}] instead of a plain string.
    This normalizes either case into plain text."""
    if isinstance(message_content, str):
        return message_content
    if isinstance(message_content, list):
        parts = []
        for block in message_content:
            if isinstance(block, dict) and "text" in block:
                parts.append(block["text"])
            elif isinstance(block, str):
                parts.append(block)
        return "\n".join(parts)
    return str(message_content)


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # step 1 - search agent
    print("\n" + "=" * 50)
    print("step 1 - search agent is working ...")
    print("=" * 50)
    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = extract_text(search_result["messages"][-1].content)
    print("\nsearch result:\n", state["search_results"])

    # step 2 - reader agent
    print("\n" + "=" * 50)
    print("step 2 - reader agent is scraping top resources ...")
    print("=" * 50)
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"find a 'URL:' line and scrape that page for deeper content.\n\n"
            f"Search Results:\n{state['search_results']}"
        )]
    })
    state["scraped_content"] = extract_text(reader_result["messages"][-1].content)
    print("\nscraped content:\n", state["scraped_content"])

    # step 3 - writer chain
    print("\n" + "=" * 50)
    print("step 3 - writer is drafting the report ...")
    print("=" * 50)
    research_combined = (
        f"SEARCH RESULTS:\n{state['search_results']}\n\n"
        f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
    )
    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })
    print("\nfinal report:\n", state["report"])

    # step 4 - critic chain
    print("\n" + "=" * 50)
    print("step 4 - critic is reviewing the report ...")
    print("=" * 50)
    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })
    print("\ncritic report:\n", state["feedback"])

    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")
    run_research_pipeline(topic)
