from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_scapping,web_search
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatMistralAI(model="mistral-small-2603", temperature=0)

def search_agent():
    return create_agent(
    model=llm,
    tools=[web_search],
    )

def web_scapping_agent():
    return create_agent(
        model=llm,
        tools=[web_scapping]
    )


writer_prompt = ChatPromptTemplate.from_messages([
    ("system",""" you are an expert research writer. write clear, structured and insightful reports."""),
    ("human","""write a detailed research report on the topic below.
     {topic}

     Research Gathered:
     {research}

     structure the report as:
     - Introduction
     - Key Findings(minimun 3 well-explained points)
     - Conclusion
     - Sources (list all URLs found in the research)

     Be detailed , factual and professional.
      """)
])

writer_chain = writer_prompt | llm | StrOutputParser()


critic_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a sharp and constructive research critic. Be honest and specific.
            """
        ),
        (
            "human",
            """
            review the research report below and evaluate it strictly.

            Research Report:
            {report}

            respond in this exact format:

            scores: X/10

            Strengths:
            - ...
            - ...

            Weaknesses:
            - ...
            - ...

            Missing Information:
            - ...

            Areas to Improvements:
            - ...
            - ...

            one line final Verdict:
            ...
            """
        )
    ]
)

critic_chain = critic_prompt | llm | StrOutputParser()


