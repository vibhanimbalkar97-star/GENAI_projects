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
    print("DEBUG 1: Search Agent starting", flush=True)
    search_agent   = build_search_agent()
    
    search_result = search_agent.invoke({
            "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })

    print("DEBUG 2: Search Agent invoked successfully", flush=True)
    
    state['search_results'] = search_result["messages"][-1].content
    print("DEBUG 3: COMPLETE SEARCH OUTPUT:", flush=True)
    print(state["search_results"], flush=True)
    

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
    
    reader_result = reader_agent.invoke({
            "messages":[("user", 
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:3000]}"
             )]
        })
        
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