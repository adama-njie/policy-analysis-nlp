def extract_subject_object_pairs(doc):
    results = []

    for sent in doc.sents:
        subjects = [t.text for t in sent if t.dep_ == "nsubj"]
        objects = [t.text for t in sent if t.dep_ == "dobj"]

        if subjects or objects:
            results.append({
                "sentence": sent.text,
                "subjects": subjects,
                "objects": objects
            })

    return results
