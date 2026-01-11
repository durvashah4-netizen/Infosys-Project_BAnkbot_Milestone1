# nlu_engine/entity_extractor.py
import re

class EntityExtractor:
    

    def __init__(self):
        self.rules = {
            "amount": r"\b\d+(?:\.\d+)?\b",
            "atm_location": r"(near|at)\s+[A-Za-z ]+",
            "card_number": r"\b\d{4}-\d{4}-\d{4}-\d{4}\b",
            "account_number": r"\b\d{8,16}\b"
        }

    def extract(self, text):
        entities = {}

        amt = re.search(r"\b\d+(\.\d+)?\b", text)
        if amt:
            entities["amount"] = float(amt.group())

        acc = re.search(r"\b\d{8,16}\b", text)
        if acc:
            entities["account_number"] = acc.group()

        loc = re.search(r"(near|at)\s+[A-Za-z ]+", text, re.IGNORECASE)
        if loc:
            entities["atm_location"] = loc.group()

        return entities