import streamlit as st
from openai import OpenAI
client = OpenAI(api_key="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")
st.title("Multi Agents")
st.write("agent 1->search agent 2->summerize agent 3->Format")
input=st.text_input("Ask any thing")
if st.button("Run Multi Agents"):
    p1=f"search for {input}"
    r1=client.chat.completions.create(model="gpt-3.5-turbo",messages=[{"role":"user","content":p1}])
    output1=r1.choices[0].message.content
    st.subheader("Search Agent")
    st.write(output1)