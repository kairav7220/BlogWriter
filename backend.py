import streamlit as st
from ddgs import DDGS
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from mistral_common.tokens.tokenizers.mistral import MistralTokenizer

llm = ChatMistralAI(model='ministral-8b-2512', temperature=0.9, api_key=st.secrets['MISTRAL_API_KEY'])

_tokenizer = None


def count_tokens(text: str) -> int:
    """Count tokens using Mistral's real tokenizer (tekken v3)."""
    global _tokenizer
    if _tokenizer is None:
        _tokenizer = MistralTokenizer.v3(is_tekken=True).instruct_tokenizer.tokenizer
    return len(_tokenizer.encode(text, bos=False, eos=False))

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
    """Research the topic on the web, then write a blog post with Mistral.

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