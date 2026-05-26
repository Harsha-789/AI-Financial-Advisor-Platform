import spacy

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")


def extract_entities(text):

    doc = nlp(text)

    entities = []

    for ent in doc.ents:

        entities.append({
            "Entity": ent.text,
            "Label": ent.label_,
            "Meaning": spacy.explain(ent.label_)
        })

    return entities