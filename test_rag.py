"""Phase 3 test: checks the taxonomy, alias normalization and vector search."""
from rag.retriever import build_vector_store, find_similar_skills, get_related, normalize_skill
from rag.skills_taxonomy import SKILLS, SKILLS_BY_NAME

# 1) Taxonomy sanity check: every related skill must exist
broken = [(s["name"], r) for s in SKILLS for r in s["related"] if r not in SKILLS_BY_NAME]
print(f"1) Taxonomy: {len(SKILLS)} skills, broken relations: {broken or 'none'}\n")

# 2) Build the vector store
print("2) Building the ChromaDB store (first run downloads a small embedding model)...")
build_vector_store()
print("   OK\n")

# 3) Alias normalization
print("3) Alias normalization:")
for s in ["ReactJS", "ML", "postgres", "Réseaux de neurones", "Cobol"]:
    print(f"   {s!r} -> {normalize_skill(s)}")

# 4) Related skills
print(f"\n4) Related to 'PyTorch': {get_related('PyTorch')}")

# 5) Vector search (RAG)
print("\n5) Vector search:")
for q in ["PyTorch", "image classification with CNN", "pipelines de déploiement", "Hugging Face transformers"]:
    print(f"   {q!r} -> {find_similar_skills(q, k=3)}")