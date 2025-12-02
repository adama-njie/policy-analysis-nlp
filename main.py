import os
import PyPDF2
from pipeline.nlp_pipeline import create_nlp_pipeline
from modules.summarizer import summarize
from modules.information_extraction import extract_subject_object_pairs
from modules.kwic import kwic

def load_text_from_file(filepath: str) -> str:
    """
    Load text from either a .txt or .pdf file.
    """
    ext = os.path.splitext(filepath)[1].lower()
    text = ""

    if ext == ".txt":
        # Read plain text file
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

    elif ext == ".pdf":
        # Read PDF file
        with open(filepath, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

    else:
        raise ValueError(f"Unsupported file type: {ext}")

    return text

if __name__ == "__main__":
    nlp = create_nlp_pipeline()

    # Change this path to either a .txt or .pdf file
    filepath = "data/sample_policy.txt"

    text = load_text_from_file(filepath)
    doc = nlp(text)

    print("\nEntities:")
    for ent in doc.ents:
        print(ent.text, ent.label_)

    print("\nSummary:")
    print(summarize(text))

    print("\nSubject/Object Pairs:")
    print(extract_subject_object_pairs(doc))

    print("\nKWIC for 'carbon':")
    print(kwic(doc, "carbon"))