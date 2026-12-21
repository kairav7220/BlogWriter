import os

import streamlit as st
from ddgs import DDGS
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

load_dotenv()


def _get(key: str, default=None):
    try:
        return st.secrets[key]
    except Exception:
        return os.getenv(key, default)


llm = ChatGroq(
    model='qwen/qwen3.8-27b',
    temperature=0.9,
    api_key=_get('GROQ_API_KEY'),
)


def count_tokens(text: str) -> int:
    return max(1, len(text) // 4)

SYSTEM_PROMPT = (
    'You are an expert content and blog writer. Write a high-quality, engaging '
    'blog post based on the topic and the real-world context provided. '
    'Keep it under 4000 words. No filler, no sign-offs.'
)


def search_web(query: str, max_results: int = 5) -> list[dict]:
    '''Search the live web for the given query and return results.'''
    try:
        with DDGS(timeout=20) as ddgs:
            return list(ddgs.text(query, max_results=max_results))
    except Exception:
        return []


def generate_blog(topic: str) -> tuple[str, list[dict]]:
    """Research the topic on the web, then write a blog post.

    Returns a tuple of (blog_post, sources) so the UI can show citations.
    """
    web_context = search_web(topic)
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "Topic: {topic}\nReal-world context:\n{web_context}\n\nWrite the blog post now:"),
    ])
    messages = prompt.format_messages(topic=topic, web_context=web_context)
    response = llm.invoke(messages)
    return response.content, web_context
