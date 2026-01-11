import streamlit as st
st.set_page_config(page_title="BankBot NLU", layout="wide")
import os
import sys
import json

from nlu_engine.infer_intent import IntentClassifier
from nlu_engine.entity_extractor import EntityExtractor
from nlu_engine.train_intent import TrainConfig 
from nlu_engine.train_intent import train_model, TrainConfig
  # ✅ FIX
start_training_button = st.button("Start Training")
if start_training_button:
    config = TrainConfig(epochs=3, batch_size=8)
    train_model(config)

# paths
INTENTS_PATH = "nlu_engine/intents.json"

# load NLU
clf = IntentClassifier(INTENTS_PATH)
clf.load_training_data()
entity = EntityExtractor()


st.title("BankBot — Intent + Entity Demo")

# ✅✅✅ SIDEBAR (YEH PEHLE COL1 KE ANDAR THA — GALAT)
st.sidebar.header("🧠 Train Model")

epochs = st.sidebar.number_input("Epochs", min_value=1, value=3)
batch_size = st.sidebar.number_input("Batch size", min_value=1, value=8)
lr = st.sidebar.number_input(
    "Learning rate",
    value=0.00002,
    format="%.6f"
)


col1, col2 = st.columns([1, 2])

# ---------- LEFT ----------
with col1:
    
    
    
    if st.sidebar.button("Start training"):
         with st.spinner("Training model..."):
           config = TrainConfig(
            epochs=epochs,
            batch_size=batch_size,
            lr=lr
        )
         clf.train(config)
    st.sidebar.success("✅ Model trained successfully")
    
    st.header("Intents (edit s add)")

    for intent, examples in clf.intents.items():
        with st.expander(f"{intent} ({len(examples)} examples)"):

            # show existing examples
            for ex in examples:
                st.write("•", ex)

            # add new example
            new_example = st.text_input(
                f"Add example to {intent}",
                key=f"{intent}_example"
            )

            if st.button(f"Add to {intent}", key=f"{intent}_btn"):
                if new_example.strip():
                    examples.append(new_example.strip())

                    # save back to intents.json
                    with open(INTENTS_PATH, "w") as f:
                        json.dump(clf.intents, f, indent=2)

                    clf.load_training_data()
                    st.success(f"Example added to {intent} ✅")
            
# ---------- RIGHT ----------
with col2:
    st.header("Demo — Intent & Entity")

    query = st.text_area("Enter user query")

    if st.button("Predict"):
        intent = clf.predict(query)
        ents = entity.extract(query)

        st.success(f"Intent: {intent}")
        st.json(ents)

    st.subheader("Quick test")
    if st.button("Run sample tests"):
        samples = [
            "send 500 to my friend",
            "what is my balance",
            "block my debit card",
            "find atm near airport"
        ]

        for q in samples:
            st.write("----")
            st.write("Query:", q)
            st.write("Intent:", clf.predict(q))
            st.write("Entities:", entity.extract(q))
    st.header("NLU Inference")

    query = st.text_area("Enter user query", key="nlu_query")

    if st.button("Analyze"):
        st.subheader("Intent Recognition")

        intent_scores = clf.predict_with_scores(query)

        for intent, score in list(intent_scores.items())[:5]:
            col_i, col_s = st.columns([3,1])
            with col_i:
                st.write(intent.replace("_", " ").title())
            with col_s:
                st.write(f"{score:.2f}")

        st.subheader("Entity Extraction")

        ents = entity.extract(query)

        if ents:
            st.json(ents)
        else:
            st.info("No entities found.")