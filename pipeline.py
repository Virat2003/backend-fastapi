from agents import search_agent, web_scapping_agent,writer_chain, critic_chain


def run_research_pipeline(topic:str) -> dict:

    state = {}

    # step - 2 
    # search agent working
    search_age = search_agent()
    search_result = search_age.invoke({
        "messages": [("user",f"find recent reliable and detailed information about: {topic}")]
    })

    state["search_results"] = search_result["messages"][-1].content
    # print("\n search result: ", state["search_results"])


    # step - 2
    # web scapping agent
    reader_agent = web_scapping_agent()
    reader_results = reader_agent.invoke({
        "messages":[("user",
                     f"""based oon the following search results about {topic},
                     pick the most relevant URL and scrape it for deeper content. \n\n",
                     f"Search Results:\n{state['search_results'][:800]}""")]
    })

    state["scraped_content"] = reader_results["messages"][-1].content
    # print("\nscraped content: ", state['scraped_content'])

    # step - 3
    research_combined = (
        f"SEARCH RESULTS:\n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT: \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic":topic,
        "research":research_combined
    })

    # print(f"final_report \n:{state['report']}")


    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    # print("critic report\n", state['feedback'])

    return state

if __name__ == "__main__":
    topic = input("enter a topic: ")
    run_research_pipeline(topic)
