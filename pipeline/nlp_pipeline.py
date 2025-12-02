import spacy
from modules.data_loader import load_policy_data
from modules.pattern_builder import build_patterns

def create_nlp_pipeline():
    data = load_policy_data()

    nlp = spacy.load("en_core_web_sm")
    nlp.add_pipe("sentencizer")

    ruler = nlp.add_pipe("entity_ruler", before="ner")
    patterns = build_patterns(data)
    ruler.add_patterns(patterns)

    return nlp
