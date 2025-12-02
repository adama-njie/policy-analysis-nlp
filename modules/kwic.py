def kwic(doc, keyword, window=5):
    tokens = [t.text for t in doc]
    contexts = []

    for i, t in enumerate(tokens):
        if t.lower() == keyword.lower():
            left = " ".join(tokens[max(0, i-window):i])
            right = " ".join(tokens[i+1:i+window+1])
            contexts.append((left, t, right))

    return contexts
