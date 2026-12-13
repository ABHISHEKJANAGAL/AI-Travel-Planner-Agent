import os
import re 
from typing import TypedDict , Annotated     #to maintain shared meory in langrapgh
import operator

import psycopg

from langgraph. graph import StateGraph , START , END
from langgraph.checkpoint.postgres import PostgresSaver   #to connect postgres to langraph
from langchain_core.messages import(
    AnyMessage ,      # include every message
    HumanMessage ,     
    AIMessage ,        # all the ai message handle by this class
    SystemMessage     # this class rep jo hum system ko prompt dete h 
)

from langchain_groq import ChatGroq

from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flight

from dotenv import load_dotenv




load_dotenv()

llm = ChatGroq(
    model = "openai/gpt-oss-120b"
)



DATABASE_URL = os.getenv("DATABASE_URL")

class TravelState(TypedDict):
    messages : Annotated[list[AnyMessage] , operator.add]
    user_query : str
    flight_results : str
    hotel_results : str
    itinerary : str
    llm_calls : int
    
    
def flight_agent(state: TravelState):
    query = state["user_query"]
    flight_data = search_flight(query)
    return{
        "flight_results" : flight_data,
        "messages" : [
            AIMessage(content=f"Flight results fetched")
        ],
        "llm_calls" : state.get("llm_calls" , 0) + 1
    }
def hotel_agent(state):

    user_query = state["user_query"]

    match = re.search(
        r"from (.+?) to (.+?)(?: for | with |$)",
        user_query,
        re.IGNORECASE
    )

    if match:
        destination = match.group(2).strip()
    else:
        destination = user_query

    query = (
        f"Budget hotels and hostels in {destination}. "
        "Include hotel names, locations and approximate prices."
    )

    hotel_result = tavily_search(query)

    return {
        "hotel_results": hotel_result,
        "messages": [AIMessage(content="Hotel information fetched")],
        "llm_calls": state.get("llm_calls", 0) + 1
    }

def itinerary_agent(state: TravelState):

    prompt = prompt = f"""
You are a professional AI travel planner.

Create a realistic and budget-friendly travel itinerary.

USER REQUEST:
{state['user_query']}

FLIGHT INFORMATION:
{state['flight_results']}

HOTEL INFORMATION:
{state['hotel_results']}

IMPORTANT RULES:
1. Never invent flight numbers, PNR numbers or train details.
2. Never claim that a ticket or hotel is booked.
3. Use only the flight and hotel information provided above.
4. If information is unavailable, clearly mention it.
5. Treat prices as approximate unless verified by the API.
6. Make sure the total estimated budget is calculated correctly.
7. Keep travel timings and distances realistic.
8. Clearly separate verified information from estimates.
9. Never use old training data as current travel prices.
10. Never provide specific flight numbers or departure timings
    unless they are present in the API results.
11. If API results contain outdated or incomplete information,
    clearly mention that the information needs verification.
12. The flight API currently provides airline name, departure airport,
    arrival airport and flight status only.

13. Do not generate flight numbers, departure timings,
    arrival timings or ticket prices.

14. Clearly tell the user that flight fares and schedules
    need to be checked separately.

Generate the itinerary with:
- Travel overview
- Flight information
- Hotel suggestions
- Day-wise itinerary
- Estimated budget breakdown
- Practical travel tips
"""

    response = llm.invoke([
        SystemMessage(
            content="You are an expert travel planner"
        ),
        HumanMessage(content=prompt)
    ])

    return {
        "itinerary": response.content,
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }
    
    
# Final Response Agent
def final_agent(state: TravelState):

    final_prompt =final_prompt = f"""
You are the final response generator for an AI Travel Planner.

Prepare a clean, well-organized travel plan using the information below.

FLIGHT RESULTS:
{state['flight_results']}

HOTEL RESULTS:
{state['hotel_results']}

GENERATED ITINERARY:
{state['itinerary']}

STRICT RULES:
1. Do not add new flight or hotel information.
2. Do not invent prices, timings, booking IDs or availability.
3. Do not claim that anything has been booked.
4. Clearly label estimated prices as approximate.
5. If information is missing, mention that it could not be verified.
6. Preserve the original itinerary details.
7. Present the final answer in simple, readable sections.

Include:
- Trip Overview
- Flight Details
- Hotel Suggestions
- Day-wise Itinerary
- Estimated Budget
- Important Notes
"""

    response = llm.invoke([
        HumanMessage(content=final_prompt)
    ])

    return {
        "messages": [response],
        "llm_calls": state.get("llm_calls", 0) + 1
    }
    
graph = StateGraph(TravelState)

graph.add_node("flight_agent", flight_agent)
graph.add_node("hotel_agent", hotel_agent)
graph.add_node("itinerary_agent", itinerary_agent)
graph.add_node("final_agent", final_agent)

graph.add_edge(START, "flight_agent")
graph.add_edge("flight_agent", "hotel_agent")
graph.add_edge("hotel_agent", "itinerary_agent")
graph.add_edge("itinerary_agent", "final_agent")
graph.add_edge("final_agent", END)


# Persistent connection so both CLI and Streamlit can share the compiled app

from psycopg.rows import dict_row
_conn = psycopg.connect(
    DATABASE_URL,
    autocommit=True,
    row_factory=dict_row
)
checkpointer = PostgresSaver(_conn)
checkpointer.setup()

app = graph.compile(checkpointer=checkpointer)


if __name__ == "__main__":
    config = {
        "configurable": {
            "thread_id": "user_aarohi"
        }
    }

    user_input = input("Enter travel request: ")


    result = app.invoke(
        {
            "messages": [
                HumanMessage(content=user_input)
            ],
            "user_query": user_input,
            "flight_results": "",
            "hotel_results": "",
            "itinerary": "",
            "llm_calls": 0
        },
        config=config
    )

    print("\nFINAL RESPONSE:\n")
    print(result["messages"][-1].content)


 