import uvicorn
from fastapi import FastAPI, Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.groq_llm import GroqLLM

from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

@app.post("/blogs")
async def create_blogs(topic: str = None, language: str = None):
    # data = await request.json()
    # topic = data.get("topic", "")
    
    groq_llm = GroqLLM()
    llm = groq_llm.get_llm()
    
    graph_builder = GraphBuilder(llm)
    
    if topic and language:
        graph = graph_builder.setup_graph(usecase="language")
        state = graph.invoke({"topic": topic, "current_language": language.lower()})
    elif topic:
        graph = graph_builder.setup_graph(usecase="topic")
        state = graph.invoke({"topic": topic})
        
    return {"data": state}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)