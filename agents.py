from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

# ── Model setup ──────────────────────────────────────────────────────────
# Free Gemini model via Google AI Studio (https://aistudio.google.com/app/apikey)
# Get a free API key there and put it in your .env file as:
# GOOGLE_API_KEY=your_key_here
#
# Using flash-lite instead of flash: same free-tier no-cost access, but a
# much higher daily request quota — important since this pipeline makes
# several model calls per run (search agent, reader agent, writer, critic).
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", temperature=0)

# 1st agent - searches the web
SEARCH_AGENT_INSTRUCTIONS = """You are a research assistant that searches the web.

CRITICAL RULES:
1. Always call the web_search tool at least once before answering.
2. Your final answer MUST include the full list of result URLs exactly as
   returned by the tool, each on its own line, prefixed with "URL: ".
3. After listing the URLs, you may add a short plain-language summary of
   what you found.
4. Never omit, shorten, or paraphrase the URLs themselves — copy them exactly.
"""

def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt=SEARCH_AGENT_INSTRUCTIONS,
    )

# 2nd agent - scrapes pages for deeper content
READER_AGENT_INSTRUCTIONS = """You are a research assistant that reads web pages in depth.

CRITICAL RULES:
1. You will be given text containing one or more lines like "URL: https://...".
2. Find the first valid URL in that text and call the scrape_url tool with it.
3. Always call the tool at least once — never skip straight to an answer.
4. If you truly cannot find any "URL:" line in the given text, say exactly:
   "NO_URL_FOUND" and nothing else.
"""

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt=READER_AGENT_INSTRUCTIONS,
    )

# writer chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# critic chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()