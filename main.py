from  states import *
from  prompts import *
from langchain_groq import ChatGroq
from langgraph.constants import END ,START
from langgraph.graph import StateGraph
from dotenv import load_dotenv
load_dotenv()


#----Model Declaration----
model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

#----Nodes----
def PlannerNode(state :dict)-> dict :
    """Converts user prompt into a structured Plan."""
    user_input= state["user_prompt"]
    res= model.with_structured_output(Schema).invoke(planner_prompt(user_input))
    if res is None :
        return ValueError("planner does not executed")
    return {"plan": res}


#----Adding nodes----
graph= StateGraph(dict)
graph.add_node("Planner",PlannerNode)

#----Adding edges----

graph.add_edge(START,"Planner")
graph.add_edge("Planner",END)

app = graph.compile()

# from IPython.display import Image, display
# # Show the agent
# display(Image(graph.get_graph(xray=True).draw_mermaid_png()))

# Invoke

from langchain_core.messages import HumanMessage
result = app.invoke({"user_prompt": "Build a simple calculator app"})
print("\nResult:", result)
# print("\nResult:", result.stack)
# print("\nResult:", result.features)
# print("\nResult:", result.structure)