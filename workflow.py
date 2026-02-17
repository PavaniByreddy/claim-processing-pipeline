from langgraph.graph import StateGraph
from typing import TypedDict
from agents import segregator_agent, id_agent, discharge_agent, bill_agent

class ClaimState(TypedDict):
    claim_id: str
    pages: list
    classified: dict
    id_data: dict
    discharge_data: dict
    bill_data: dict
    final_output: dict


def segregator_node(state: ClaimState):
    classified = segregator_agent(state["pages"])
    return {"classified": classified}


def id_node(state: ClaimState):
    return {"id_data": id_agent(state["classified"]["identity_document"])}


def discharge_node(state: ClaimState):
    return {"discharge_data": discharge_agent(state["classified"]["discharge_summary"])}


def bill_node(state: ClaimState):
    return {"bill_data": bill_agent(state["classified"]["itemized_bill"])}


def aggregator_node(state: ClaimState):
    return {
        "final_output": {
            "claim_id": state["claim_id"],
            "identity": state["id_data"],
            "discharge_summary": state["discharge_data"],
            "billing": state["bill_data"]
        }
    }


def build_graph():
    graph = StateGraph(ClaimState)

    graph.add_node("segregator", segregator_node)
    graph.add_node("id_agent", id_node)
    graph.add_node("discharge_agent", discharge_node)
    graph.add_node("bill_agent", bill_node)
    graph.add_node("aggregator", aggregator_node)

    graph.set_entry_point("segregator")
    graph.add_edge("segregator", "id_agent")
    graph.add_edge("segregator", "discharge_agent")
    graph.add_edge("segregator", "bill_agent")

    graph.add_edge("id_agent", "aggregator")
    graph.add_edge("discharge_agent", "aggregator")
    graph.add_edge("bill_agent", "aggregator")

    graph.set_finish_point("aggregator")

    return graph.compile()
