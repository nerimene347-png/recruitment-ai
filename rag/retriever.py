"""RAG over the skills taxonomy: alias normalization + vector similarity search (ChromaDB)."""
from typing import Dict, List, Optional

import chromadb

from rag.skills_taxonomy import SKILLS, SKILLS_BY_NAME

DB_PATH = "chroma_db"
COLLECTION_NAME = "skills"

_client = chromadb.PersistentClient(path=DB_PATH)

# lowercase alias -> canonical name (exact matching, deterministic)
_ALIAS_MAP: Dict[str, str] = {}
for _skill in SKILLS:
    _ALIAS_MAP[_skill["name"].lower()] = _skill["name"]
    for _alias in _skill["aliases"]:
        _ALIAS_MAP[_alias.lower()] = _skill["name"]


def build_vector_store() -> None:
    """(Re)build the ChromaDB collection from the taxonomy."""
    try:
        _client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass  # the collection did not exist yet

    collection = _client.create_collection(
        name=COLLECTION_NAME,
        configuration={"hnsw": {"space": "cosine"}},
    )
    collection.add(
        ids=[s["name"] for s in SKILLS],
        documents=[
            f"{s['name']}. Also called: {', '.join(s['aliases'])}. "
            f"Related to: {', '.join(s['related'])}. Domain: {s['category']}."
            for s in SKILLS
        ],
        metadatas=[{"name": s["name"], "category": s["category"]} for s in SKILLS],
    )


def _get_collection():
    """Return the collection, building it on first use."""
    collection = _client.get_or_create_collection(
        name=COLLECTION_NAME,
        configuration={"hnsw": {"space": "cosine"}},
    )
    if collection.count() == 0:
        build_vector_store()
        collection = _client.get_collection(COLLECTION_NAME)
    return collection


def normalize_skill(skill: str) -> Optional[str]:
    """Return the canonical skill name if the skill (or an alias) is known, else None."""
    return _ALIAS_MAP.get(skill.strip().lower())


def get_related(canonical_name: str) -> List[str]:
    """Return the skills directly related to a canonical skill."""
    entry = SKILLS_BY_NAME.get(canonical_name)
    return list(entry["related"]) if entry else []


def find_similar_skills(query: str, k: int = 3) -> List[dict]:
    """Vector search: return the k closest taxonomy skills as {'name', 'similarity'} (0 to 1)."""
    result = _get_collection().query(query_texts=[query], n_results=k)
    names = [m["name"] for m in result["metadatas"][0]]
    distances = result["distances"][0]
    return [
        {"name": n, "similarity": round(1 - d, 3)}
        for n, d in zip(names, distances)
    ]