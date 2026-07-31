import os
from typing import TypedDict

from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# ----------------------
# State
# ----------------------

class BookingState(TypedDict):
    customer: str
    members: int
    date: str
    time: str
    status: str


# ----------------------
# Nodes
# ----------------------

def receive_booking(state: BookingState):
    print("\nBooking Request Received")
    state["status"] = "Request Received"
    return state


def check_availability(state: BookingState):
    print("Checking Table Availability...")

    # Simple logic
    if state["members"] <= 8:
        state["status"] = "Table Available"
    else:
        state["status"] = "Table Not Available"

    return state


def availability_decision(state: BookingState):
    if state["status"] == "Table Available":
        return "confirm"

    return END


def confirm_booking(state: BookingState):
    print("Booking Confirmed")
    state["status"] = "Confirmed"

    prompt = ChatPromptTemplate.from_template("""
You are a restaurant booking assistant.

Write ONLY a short booking confirmation.

Customer: {customer}
Family Members: {members}
Date: {date}
Time: {time}

Format:

Dear {customer},

Your table has been successfully booked.

Booking Details:
- Family Members: {members}
- Date: {date}
- Time: {time}

We look forward to serving you.

Best Regards,
Restaurant Team

Return only the confirmation.
""")

    chain = prompt | llm

    response = chain.invoke({
        "customer": state["customer"],
        "members": state["members"],
        "date": state["date"],
        "time": state["time"]
    })

    print("\n------ Booking Confirmation ------\n")
    print(response.content)

    return state


# ----------------------
# Graph
# ----------------------

graph = StateGraph(BookingState)

graph.add_node("receive", receive_booking)
graph.add_node("availability", check_availability)
graph.add_node("confirm", confirm_booking)

graph.set_entry_point("receive")

graph.add_edge("receive", "availability")

graph.add_conditional_edges(
    "availability",
    availability_decision
)

graph.add_edge("confirm", END)

app = graph.compile()
# ----------------------
# Export Graph Image
# ----------------------

from graphviz import Source

graph_png = app.get_graph().draw_mermaid_png()

with open("restaurant_booking_flow.png", "wb") as f:
    f.write(graph_png)

print("\nFlowchart image saved as restaurant_booking_flow.png")
# ----------------------
# User Input
# ----------------------

customer = input("Customer Name: ")
members = int(input("Number of Family Members: "))
date = input("Booking Date (DD-MM-YYYY): ")
time = input("Booking Time: ")

result = app.invoke({
    "customer": customer,
    "members": members,
    "date": date,
    "time": time,
    "status": ""
})

print("\nFinal Status:", result["status"])

if result["status"] == "Table Not Available":
    print("\nSorry! No table is available for the requested family size.")