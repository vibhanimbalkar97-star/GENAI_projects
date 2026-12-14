from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.core.llm import llm

writer_prompt = ChatPromptTemplate.from_messages([
    ( "system",
        """
        You are a professional AI research report writer.

        Rules:
        - Use only the provided research information.
        - Do not invent facts, statistics, or sources.
        - Do not generate placeholders like [Your Name] or [Organization].
        - Do not add unnecessary cover page details.
        - Write in clear, professional Markdown.
        - Include source URLs wherever available.
        - If information is missing, mention it honestly.
        """
    ),
    (
        "human",
        """
        Create a detailed research report on this topic:

        {topic}

        Research Data:
        {research}

        Use exactly this structure:

        # Research Report: [Topic]

        ## Introduction
        Briefly explain the topic and its importance.

        ## Key Developments
        Explain the major developments using clear headings and bullet points.

        ## Current Trends
        Describe important trends based on the provided research.

        ## Challenges and Limitations
        Explain the key challenges and limitations.

        ## Future Outlook
        Discuss possible future directions based on the research.

        ## Conclusion
        Summarize the major findings.

        ## Sources

        IMPORTANT SOURCE RULES:

        - Include the actual URLs from the provided research data.
        - Every source must be a clickable Markdown link.
        - Use this exact format:

        - [TechCrunch](https://actual-source-url.com)
        - [MIT Technology Review](https://actual-source-url.com)

        - Do not write source names without URLs.
        - Never invent, guess, or generate fake URLs.
        - Do not include sources that have no URL in the research data.
        - Use at least 5 reliable and relevant sources.
        - If no valid source URLs are available, write:
        "No verified source URLs available."
        """
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()
