from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.core.llm import llm

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer."),
    ("human", """
    Write a research report on: {topic}

    Research:
    {research}

    Structure:
    - Introduction
    - Key Findings
    - Conclusion
    - Sources
    Be detailed, factual and professional.
    """)
])

writer_chain = writer_prompt | llm | StrOutputParser()
