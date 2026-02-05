from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

def is_repeated(current, history, threshold=0.85):
    if not history:
        return False
    emb1 = model.encode(current, convert_to_tensor=True)
    emb2 = model.encode(history[-1], convert_to_tensor=True)
    return util.cos_sim(emb1, emb2).item() > threshold
