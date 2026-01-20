import time
import os
from langchain_openai import ChatOpenAI
from openai import APIStatusError
import streamlit as st



cloud_llm = ChatOpenAI(
    model="nvidia/nemotron-3-nano-30b-a3b:free",
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
    
)

# cloud_llm = ChatOpenAI(
#     model="gpt-4.1-mini",
#     api_key=os.environ["OPENAI_API_KEY"],
#     #base_url="https://openrouter.ai/api/v1",
    
# )

local_llm = ChatOpenAI(
    model=os.environ["LLM_MODEL"],
    api_key="unused",
    base_url=os.environ["LLM_URL"],
    timeout=120,
)

# print(local_llm.invoke("Hello, how are you?").content)




# max_attempts = 60
# sleep_interval = 5


# for attempt in range(1, max_attempts + 1):
#     try:
#         response = local_llm.invoke(prompt)
#         print(response.content)
#         break

#     except APIStatusError as e:
#         code = getattr(e, 'status_code', None)

#         if code in (502,503,504):
#             print(f"Model not ready, HTTP {code}, attempt {attempt}/{max_attempts}. Retrying in {sleep_interval}s...")
#             time.sleep(sleep_interval)
#             continue
#         raise

#     except (APIConnectionError, APITimeoutError) as e:
#         print(f"Connection issue: {e}, attempt {attempt}/{max_attempts}. Retrying in {sleep_interval}s...")
#         time.sleep(sleep_interval)
#         continue
# else:
#     raise RuntimeError("Model did not become ready in time.")

############################################

st.title("Talk to me...")

think_harder = st.checkbox(
    "Think harder...", 
    value=False
)

st.session_state.setdefault(
    "messages",
    []
)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Type your message here...")

if prompt: 

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    context = ""

    for message in st.session_state.messages:
        context += f"{message['role']}: {message['content']}\n"

    if think_harder:
        llm = cloud_llm
    else:
        llm = local_llm
        
    response = llm.invoke(context)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response.content
        }
    )

    with st.chat_message("assistant"):
        st.write(response.content)