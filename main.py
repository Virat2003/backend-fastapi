from fastapi import FastAPI
from pydantic import BaseModel
from pipeline import run_research_pipeline
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

print("MAIN.PY LOADED")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ResearchRequest(BaseModel):
    topic: str


@app.get("/")
def home():
    print("HOME ENDPOINT HIT")
    return {
        "message":"ResearchOS API Running"
    }

@app.post("/research")
async def research(data:ResearchRequest):

    result = run_research_pipeline(data.topic)

    return {
        "topic":data.topic,
        "report":result["report"],
        "feedback":result["feedback"]
    }


