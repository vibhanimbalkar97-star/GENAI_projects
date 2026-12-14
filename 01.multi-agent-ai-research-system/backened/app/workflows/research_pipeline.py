from app.agents.search_agent import build_search_agent
from app.agents.reader_agent import build_read_agent
from app.agents.writer_agent import writer_chain
from app.agents.critic_agent import critic_chain
from app.tools.web_search import web_search

def run_research_pipeline(topic : str, emit) -> dict:
    state = {}

    # step 1 : search
    emit({
        "type": "status",
        "agent": "search",
        "status": "running"
    })

    search_agent   = build_search_agent()

    print("DEBUG: Search Agent started")
    
    try:
        search_result = search_agent.invoke({
            "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })

        print("DEBUG: Search Agent completed")
        print("DEBUG: Search messages:", search_result["messages"])
    except Exception as e:
        print("DEBUG: SEARCH AGENT ERROR:", repr(e))
        raise

    state['search_results'] = search_result["messages"][-1].content

    emit({
        "type": "status",
        "agent": "search",
        "status": "completed"
    })

    # step 2 = read
    emit({
        "type": "status",
        "agent": "reader",
        "status": "running"
    })

    reader_agent = build_read_agent()
    print("DEBUG: Reader Agent started")

    try:
        reader_result = reader_agent.invoke({
            "messages":[("user", 
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:3000]}"
             )]
        })
        print("DEBUG: Reader Agent completed")
        print("DEBUG: Reader result:", reader_result["messages"])

    except Exception as e:
        print("DEBUG: READER AGENT ERROR:", repr(e))
        raise

    state['scraped_content'] = reader_result["messages"][-1].content

    emit({
        "type": "status",
        "agent": "reader",
        "status": "completed"
    })    

    # step - 3 writer chain
    emit({
        "type": "status",
        "agent": "writer",
        "status": "running"
    })

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state['report'] = writer_chain.invoke({
        "topic"    : topic,
        "research" : research_combined
    })
    print("DEBUG: Research data sent to Writer:", research_combined[:3000])
    emit({
        "type": "status",
        "agent": "writer",
        "status": "completed"
    })

     # Step 4: Critic
    emit({
        "type": "status",
        "agent": "critic",
        "status": "running"
    })
    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    emit({
        "type": "status",
        "agent": "critic",
        "status": "completed"
    })

    return state