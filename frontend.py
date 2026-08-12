import re

import streamlit as st
from backend import count_tokens, generate_blog

MAX_REGEN = 3

st.set_page_config(
    page_title='BlogWriter — Automated Blog Post Generator',
    page_icon=':material/edit_note:',
    layout='centered',
)

_COPY_BUTTON = st.components.v2.component(
    'copy_to_clipboard',
    html='<button id="copy-btn" type="button" class="copy-btn">Copy to clipboard</button>',
    css=(
        '.copy-btn {'
        'border: 1px solid var(--st-border-color, #e4e4e7);'
        'border-radius: var(--st-base-radius, 6px);'
        'background: var(--st-background-color, #ffffff);'
        'color: var(--st-text-color, #09090b);'
        'padding: 0.45rem 1rem;'
        'font-family: inherit;'
        'font-size: inherit;'
        'cursor: pointer;'
        '}'
        '.copy-btn:hover { background: var(--st-secondary-background-color, #fafafa); }'
    ),
    js=(
        "export default function (component) {\n"
        "  const { data, parentElement } = component;\n"
        "  const btn = parentElement.querySelector('#copy-btn');\n"
        "  if (!btn) return;\n"
        "\n"
        "  const text = (data && data.text) || '';\n"
        "\n"
        "  const fallbackCopy = () => {\n"
        "    const ta = document.createElement('textarea');\n"
        "    ta.value = text;\n"
        "    ta.style.position = 'fixed';\n"
        "    ta.style.opacity = '0';\n"
        "    document.body.appendChild(ta);\n"
        "    ta.focus();\n"
        "    ta.select();\n"
        "    let ok = false;\n"
        "    try { ok = document.execCommand('copy'); } catch (e) { ok = false; }\n"
        "    document.body.removeChild(ta);\n"
        "    return ok;\n"
        "  };\n"
        "\n"
        "  btn.onclick = () => {\n"
        "    const copied = () => {\n"
        "      btn.textContent = 'Copied!';\n"
        "      btn.style.backgroundColor = 'var(--st-green-color, #22c55e)';\n"
        "      btn.style.color = '#ffffff';\n"
        "      setTimeout(() => {\n"
        "        btn.textContent = 'Copy to clipboard';\n"
        "        btn.style.backgroundColor = '';\n"
        "        btn.style.color = '';\n"
        "      }, 2000);\n"
        "    };\n"
        "\n"
        "    if (navigator.clipboard && window.isSecureContext) {\n"
        "      navigator.clipboard.writeText(text).then(copied)\n"
        "        .catch(() => { if (fallbackCopy()) copied(); });\n"
        "    } else if (fallbackCopy()) {\n"
        "      copied();\n"
        "    }\n"
        "  };\n"
        "}\n"
    ),
)

with st.sidebar:
    st.markdown('### :material/menu_book: About')
    st.write(
        'Enter a topic and BlogWriter researches the live web, then drafts a '
        'short, high-impact post.'
    )
    st.space('small')
    st.caption('App v1.0.0')

st.markdown('## :material/edit_note: BlogWriter', text_alignment='center')
st.caption(
    'A topic in, a researched post out.',
    text_alignment='center',
)
st.space('small')

with st.container(border=True):
    topic = st.text_input(
        'What should we write about?',
        placeholder='e.g. James Webb Telescope latest discovery',
        label_visibility='collapsed',
    )
    generate = st.button(
        'Generate blog post',
        type='primary',
        icon=':material/auto_awesome:',
        width='stretch',
    )

if 'regens_left' not in st.session_state:
    st.session_state.regens_left = MAX_REGEN

if generate:
    if topic.strip():
        with st.spinner('Searching the web and drafting your post...'):
            post, sources = generate_blog(topic.strip())
        st.session_state.post = post
        st.session_state.sources = sources
        st.session_state.regens_left = MAX_REGEN
        st.toast('Blog post generated', icon=':material/check_circle:')
    else:
        st.warning('Please enter a topic before generating.', icon=':material/warning:')

if post := st.session_state.get('post'):
    st.markdown(':green-badge[Backed by live web research]')
    with st.container(border=True):
        st.markdown(post)
        st.space('small')
        st.caption(
            f'**{len(post.split())} words** · **{count_tokens(post)} tokens**'
        )

    safe_name = re.sub(r'[^a-z0-9-]+', '', topic.strip().lower().replace(' ', '-')) or 'blog-post'
    with st.container(horizontal=True):
        st.download_button(
            'Download as .md',
            data=post,
            file_name=f'{safe_name}.md',
            mime='text/markdown',
            icon=':material/download:',
        )
        _COPY_BUTTON(data={'text': post}, width='content', height='content')
        regens_left = st.session_state.regens_left
        regenerate = st.button(
            f'Regenerate ({regens_left} left)' if regens_left > 0 else 'Regenerate',
            icon=':material/refresh:',
            disabled=regens_left <= 0,
        )
        if regenerate:
            with st.spinner('Regenerating your post...'):
                post, sources = generate_blog(topic.strip())
            st.session_state.post = post
            st.session_state.sources = sources
            st.session_state.regens_left -= 1
            st.toast(
                f'Regenerated ({st.session_state.regens_left} left)',
                icon=':material/refresh:',
            )
            st.rerun()

    sources = st.session_state.get('sources') or []
    if sources:
        with st.expander(f'Sources ({len(sources)})', icon=':material/link:'):
            for item in sources:
                title = item.get('title') or 'Untitled'
                href = item.get('href') or ''
                body = item.get('body') or ''
                st.markdown(f'- [{title}]({href})')
                if body:
                    st.caption(body[:140])
