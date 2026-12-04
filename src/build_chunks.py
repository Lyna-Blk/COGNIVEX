import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
META_JSON = ROOT / "data" / "processed" / "corpus_metadata.json"
OUTPUT_FILE = ROOT / "data" / "processed" / "chunks.jsonl"

MAX_WORDS = 150
OVERLAP_WORDS = 25

SKIP_TEXT_QUALITIES = {"no_text", "low_text"}
MIN_IMAGE_CHARS = 100

PAGE_MARKER_RE = re.compile(
    r"^(?:#{1,3}\s*|---\s*)?page\s+(\d+)\b.*$",
    flags=re.IGNORECASE | re.MULTILINE,
)


def strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("\n---\n", 1)
        if len(parts) == 2:
            return parts[1].strip()
    return text.strip()


def split_into_pages(text: str) -> list[tuple[int | None, str]]:
    matches = list(PAGE_MARKER_RE.finditer(text))
    if not matches:
        return [(None, text)]

    pages = []
    for idx, m in enumerate(matches):
        page_num = int(m.group(1))
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        page_body = text[start:end].strip()
        if page_body:
            pages.append((page_num, page_body))
    return pages or [(None, text)]


def split_words(text: str, max_words: int = MAX_WORDS, overlap: int = OVERLAP_WORDS) -> list[str]:
    words = text.split()
    if not words:
        return []

    chunks = []
    start = 0
    while start < len(words):
        end = min(start + max_words, len(words))
        chunk = " ".join(words[start:end]).strip()
        if chunk:
            chunks.append(chunk)
        if end == len(words):
            break
        start = end - overlap
    return chunks


def build_fiche_chunk(entry: dict) -> dict | None:
    fiche = entry.get("fiche_dci") or {}
    if not fiche.get("exists"):
        return None

    dci = entry["dci"]
    norm_dci = entry["normalized_dci"]
    atc = fiche.get("code_atc") or "Non renseigné"
    miph = fiche.get("present_dans_miph") or "Non renseigné"
    ver = fiche.get("version_nomenclature") or "Non renseigné"
    remarques = fiche.get("remarques") or ""

    produits = fiche.get("produits") or []
    prod_lines = []
    for p in produits:
        b = p.get("brand", "").strip()
        f = p.get("form", "").strip()
        d = p.get("dosage", "").strip()
        lab = p.get("laboratoire", "").strip()
        if b and f:
            line = f"- {b} | {f} | {d}" + (f" ({lab})" if lab else "")
            prod_lines.append(line)

    text_parts = [
        f"Fiche DCI : {dci.upper()} (normalisé : {norm_dci})",
        f"Code ATC : {atc}",
        f"Présence nomenclature MIPH : {miph} ({ver})",
    ]
    if prod_lines:
        text_parts.append("Spécialités / noms commerciaux enregistrés :\n" + "\n".join(prod_lines))
    if remarques:
        text_parts.append(f"Précisions et règles de priorité : {remarques}")

    return {
        "chunk_id": f"{norm_dci.replace(' ', '_')}__fiche_dci__1",
        "dci": dci,
        "normalized_dci": norm_dci,
        "code_atc": atc,
        "brand": "FICHE_DCI",
        "doc_type": "fiche_dci",
        "source_type": "fiche_synthese",
        "authority_tier": 1,
        "authority_label": "fiche_dci_synthese (MIPH / ANPP)",
        "file_path": fiche.get("path"),
        "page": None,
        "text": "\n".join(text_parts),
    }


def main():
    if not META_JSON.is_file():
        raise FileNotFoundError(f"Fichier introuvable : {META_JSON}")

    meta = json.loads(META_JSON.read_text(encoding="utf-8"))
    corpus = meta.get("corpus", [])

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    total_chunks = 0
    skipped_files = 0
    processed_files = 0
    global_chunk_counter = 0

    with OUTPUT_FILE.open("w", encoding="utf-8") as out:
        for entry in corpus:
            dci = entry["dci"]
            norm_dci = entry["normalized_dci"]
            code_atc = (entry.get("fiche_dci") or {}).get("code_atc")

            fiche_chunk = build_fiche_chunk(entry)
            if fiche_chunk:
                global_chunk_counter += 1
                fiche_chunk["chunk_id"] = f"{fiche_chunk['chunk_id']}_glob{global_chunk_counter:05d}"
                out.write(json.dumps(fiche_chunk, ensure_ascii=False) + "\n")
                total_chunks += 1

            all_files = [(None, f) for f in entry.get("source_files", [])]
            for b in entry.get("brands", []):
                for f in b.get("files", []):
                    all_files.append((b["brand"], f))

            for brand_name, f in all_files:
                quality = f.get("text_quality", "ok")
                chars = f.get("extracted_chars", 0)
                proc_rel = f.get("processed_path")

                if not proc_rel or quality in SKIP_TEXT_QUALITIES:
                    skipped_files += 1
                    continue
                if quality == "image_short_text" and chars < MIN_IMAGE_CHARS:
                    skipped_files += 1
                    continue

                proc_path = ROOT / proc_rel
                if not proc_path.is_file():
                    skipped_files += 1
                    continue

                raw_text = proc_path.read_text(encoding="utf-8", errors="replace")
                clean_text = strip_frontmatter(raw_text)
                if not clean_text:
                    skipped_files += 1
                    continue

                processed_files += 1
                file_slug = re.sub(r"[^a-zA-Z0-9]+", "_", Path(f["filename"]).stem).strip("_")
                brand_label = brand_name or "GENERAL"

                pages = split_into_pages(clean_text)
                for page_num, page_text in pages:
                    chunks = split_words(page_text)
                    for chunk_text in chunks:
                        global_chunk_counter += 1
                        p_tag = f"p{page_num}" if page_num is not None else "p0"
                        chunk_id = f"{norm_dci.replace(' ', '_')}__{file_slug}__{p_tag}__glob{global_chunk_counter:05d}"

                        record = {
                            "chunk_id": chunk_id,
                            "dci": dci,
                            "normalized_dci": norm_dci,
                            "code_atc": code_atc,
                            "brand": brand_label,
                            "doc_type": f.get("doc_type", "other"),
                            "source_type": f.get("source_type", "unknown"),
                            "authority_tier": f.get("authority_tier", 6),
                            "authority_label": f.get("authority_label", ""),
                            "file_path": f.get("relative_path"),
                            "processed_path": proc_rel,
                            "page": page_num,
                            "text": chunk_text,
                        }
                        out.write(json.dumps(record, ensure_ascii=False) + "\n")
                        total_chunks += 1

    print(f"DCI traitées          : {len(corpus)}")
    print(f"Fichiers indexés      : {processed_files}")
    print(f"Fichiers ignorés      : {skipped_files}")
    print(f"Chunks générés        : {total_chunks}")
    print(f"Sortie                : {OUTPUT_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()