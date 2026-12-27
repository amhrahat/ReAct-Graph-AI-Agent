from fastapi import APIRouter, HTTPException
from langchain_core.messages import HumanMessage
from pydantic import BaseModel, Field

from langgraph_service.graph import react_graph

router = APIRouter()


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    answer: str


@router.post("/chat")
def chat(request: ChatRequest) -> ChatResponse:
    """Run one question through the agent and return its final answer."""
    try:
        result = react_graph.invoke({"messages": [HumanMessage(content=request.message)]})
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Agent error: {e}")

    return ChatResponse(answer=result["messages"][-1].text)
