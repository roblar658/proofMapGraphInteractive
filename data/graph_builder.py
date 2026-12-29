"""Validates and builds the complete English theorem-lemma-proof map with friendly everyday dialogues."""

from __future__ import annotations

from collections import defaultdict
from functools import lru_cache

from .entropy_nodes import ENTROPY_NODES
from .friendly_entropy import FRIENDLY_ENTROPY
from .friendly_huffman import FRIENDLY_HUFFMAN
from .friendly_proofs import FRIENDLY_PROOFS
from .huffman_nodes import HUFFMAN_NODES
from .papers_meta import GITHUB_REPO_BASE, LOCAL_REPO_ROOT, PAPERS
from .proof_pillars import EDGES, GUIDED_TOURS, PROOF_PILLARS

# Warm, friendly, everyday fictional people speaking in plain non-math English
VOICE_CAST: dict[str, dict] = {
    "Claire Bennett": {
        "role": "Curious Neighbor & Host",
        "studio_voice": "Sulafat",
        "cloud_chirp_voice": "en-US-Chirp3-HD-Sulafat",
        "cloud_neural_voice": "en-US-Neural2-F",
        "initials": "CB",
        "accent_token": "speaker-claire",
        "voice_label": "Sulafat · Warm US",
    },
    "Samir Patel": {
        "role": "Friendly Plain-English Guide",
        "studio_voice": "Puck",
        "cloud_chirp_voice": "en-US-Chirp3-HD-Puck",
        "cloud_neural_voice": "en-US-Neural2-D",
        "initials": "SP",
        "accent_token": "speaker-samir",
        "voice_label": "Puck · Upbeat US",
    },
    "Hannah Brooks": {
        "role": "Practical Software Friend",
        "studio_voice": "Zephyr",
        "cloud_chirp_voice": "en-US-Chirp3-HD-Zephyr",
        "cloud_neural_voice": "en-US-Neural2-C",
        "initials": "HB",
        "accent_token": "speaker-hannah",
        "voice_label": "Zephyr · Bright US",
    },
    "Owen Morales": {
        "role": "Thoughtful Storyteller",
        "studio_voice": "Charon",
        "cloud_chirp_voice": "en-US-Chirp3-HD-Charon",
        "cloud_neural_voice": "en-US-Neural2-A",
        "initials": "OM",
        "accent_token": "speaker-owen",
        "voice_label": "Charon · Seasoned US",
    },
}

DELIVERY_STYLES: dict[str, dict] = {
    "curious":    {"tone": "Curious",     "style": "curious, warm, friendly conversational tone",             "ssml_rate": "102%", "ssml_pitch": "+1st",   "web_rate": 1.02, "web_pitch": 1.05},
    "excited":    {"tone": "Upbeat",      "style": "upbeat, cheerful, friendly enthusiasm",                   "ssml_rate": "106%", "ssml_pitch": "+2st",   "web_rate": 1.06, "web_pitch": 1.10},
    "skeptical":  {"tone": "Inquisitive", "style": "playfully skeptical, friendly questioning tone",          "ssml_rate": "99%",  "ssml_pitch": "+1st",   "web_rate": 0.99, "web_pitch": 1.04},
    "awe":        {"tone": "Amazed",      "style": "genuinely amazed, warm relaxed wonder",                   "ssml_rate": "95%",  "ssml_pitch": "+0.5st", "web_rate": 0.95, "web_pitch": 1.02},
    "warm":       {"tone": "Friendly",    "style": "warm, approachable, everyday storytelling tone",          "ssml_rate": "99%",  "ssml_pitch": "0st",    "web_rate": 0.99, "web_pitch": 1.0},
    "playful":    {"tone": "Playful",     "style": "smiling, lighthearted friendly banter",                   "ssml_rate": "103%", "ssml_pitch": "+1.5st", "web_rate": 1.03, "web_pitch": 1.07},
    "amused":     {"tone": "Lighthearted","style": "warmly amused, gentle friendly chuckle",                  "ssml_rate": "101%", "ssml_pitch": "+1st",   "web_rate": 1.01, "web_pitch": 1.05},
    "dramatic":   {"tone": "Emphatic",    "style": "lively, emphatic warning with friendly pauses",           "ssml_rate": "96%",  "ssml_pitch": "-0.5st", "web_rate": 0.96, "web_pitch": 0.97},
    "urgent":     {"tone": "Alert",       "style": "animated, helpful heads-up tone",                         "ssml_rate": "104%", "ssml_pitch": "+1st",   "web_rate": 1.04, "web_pitch": 1.06},
    "thoughtful": {"tone": "Thoughtful",  "style": "calm, thoughtful, reassuring conversational pace",        "ssml_rate": "95%",  "ssml_pitch": "-0.5st", "web_rate": 0.95, "web_pitch": 0.97},
    "focused":    {"tone": "Clear",       "style": "clear, steady, approachable explanatory tone",            "ssml_rate": "100%", "ssml_pitch": "0st",    "web_rate": 1.0,  "web_pitch": 1.0},
    "triumphant": {"tone": "Delighted",   "style": "cheerful, satisfied breakthrough tone",                   "ssml_rate": "103%", "ssml_pitch": "+1.5st", "web_rate": 1.03, "web_pitch": 1.08},
}


def _enrich_turns(turns: list[dict], prefix_tag: str = "exp") -> list[dict]:
    enriched = []
    for idx, turn in enumerate(turns):
        speaker = turn["speaker"]
        emotion = turn.get("emotion", "warm")
        cast = VOICE_CAST.get(speaker, VOICE_CAST["Claire Bennett"])
        ds = DELIVERY_STYLES.get(emotion, DELIVERY_STYLES["warm"])
        enriched.append({
            "index": idx,
            "cache_tag": f"{prefix_tag}_t{idx}",
            "speaker": speaker,
            "role": cast["role"],
            "initials": cast["initials"],
            "accent_token": cast["accent_token"],
            "voice_label": cast["voice_label"],
            "studio_voice": cast["studio_voice"],
            "emotion": emotion,
            "tone": ds["tone"],
            "delivery_style": ds["style"],
            "text": turn["text"],
        })
    return enriched


def _enrich_step_guides(guides: list[dict]) -> list[dict]:
    out = []
    for idx, g in enumerate(guides):
        chat_enriched = []
        for turn in g.get("friendly_chat", []):
            speaker = turn["speaker"]
            cast = VOICE_CAST.get(speaker, VOICE_CAST["Claire Bennett"])
            chat_enriched.append({
                "speaker": speaker,
                "role": cast["role"],
                "initials": cast["initials"],
                "accent_token": cast["accent_token"],
                "text": turn["text"],
            })
        out.append({
            "step_index": idx,
            "plain_explanation": g["plain_explanation"],
            "why_needed": g["why_needed"],
            "friendly_chat": chat_enriched,
        })
    return out


def _compute_layered_layout(nodes: list[dict]) -> dict[str, dict[str, float]]:
    pos: dict[str, dict[str, float]] = {}

    proof_order = [
        "PRF-COUNTING-SERIES",
        "PRF-EXACT-INT",
        "PRF-JENSEN",
        "PRF-LOG-INEQ",
        "PRF-MCMILLAN",
        "PRF-DYADIC",
        "PRF-LEX-SANDWICH",
        "PRF-EXCHANGE",
        "PRF-DOUBLE-COUNT",
        "PRF-INDUCTION",
    ]
    x_col = {0: 190.0, 1: 630.0, 2: 1090.0, 3: 1550.0, 4: 2010.0}

    for idx, nid in enumerate(proof_order):
        pos[nid] = {"x": x_col[0], "y": 140.0 + idx * 145.0}

    entropy_order = {
        1: ["E19-T3", "E19-T1", "XE08-T1", "M18-T1"],
        2: ["E19-T2", "XE08-T2", "M18-T2", "M18-T3", "XM07-T1"],
        3: ["XE08-T3", "XM07-T2", "XM07-T3", "XM06-T1", "XM06-T2", "XH07-T1"],
        4: ["XM06-C1", "V16-T1", "V16-T2", "V16-T3", "XH07-T2", "XH07-C1"],
    }
    for layer, ids in entropy_order.items():
        count = len(ids)
        zone_top, zone_bot = 110.0, 740.0
        step = (zone_bot - zone_top) / max(count - 1, 1)
        for i, nid in enumerate(ids):
            pos[nid] = {"x": x_col[layer], "y": round(zone_top + i * step, 1)}

    huffman_order = {
        1: ["M17-T1", "M02-L1", "XE10-T1", "XE09-T1", "M01-L1"],
        2: ["M17-T2", "M02-T1", "XE10-T2", "XE10-T3", "XE09-C1", "M03-T1", "M01-T1", "V19-L1"],
        3: ["M17-C1", "M02-T2", "XM08-T1", "XE09-T2", "M03-T2", "M01-T2", "V02-T1", "V02-L1", "V19-T1", "XH08-T1"],
        4: ["XM08-C1", "XM08-T2", "V02-T2", "V19-T2", "XH08-T2", "XH08-C1"],
    }
    for layer, ids in huffman_order.items():
        count = len(ids)
        zone_top, zone_bot = 860.0, 1730.0
        step = (zone_bot - zone_top) / max(count - 1, 1)
        for i, nid in enumerate(ids):
            pos[nid] = {"x": x_col[layer], "y": round(zone_top + i * step, 1)}

    for n in nodes:
        if n["id"] not in pos:
            pos[n["id"]] = {"x": x_col.get(n.get("layer", 2), 1090.0), "y": 900.0}

    return pos


def _compute_paper_swimlane_layout(nodes: list[dict]) -> tuple[dict[str, dict[str, float]], list[dict]]:
    pos: dict[str, dict[str, float]] = {}
    zones: list[dict] = []

    entropy_papers = ["E19", "XE08", "M18", "XM06", "XM07", "V16", "XH07"]
    huffman_papers = ["M17", "XE10", "XE09", "M01", "M02", "M03", "XM08", "V02", "V19", "XH08"]

    by_paper: dict[str, list[dict]] = defaultdict(list)
    for n in nodes:
        by_paper[n["paper"]].append(n)

    proofs = by_paper["PROOF"]
    zones.append({
        "id": "ZONE-PROOF",
        "paper": "PROOF",
        "series": "Proof",
        "title": "10 Shared Proof Pillars",
        "difficulty": "Foundations",
        "x": 60,
        "y": 50,
        "w": 2680,
        "h": 175,
    })
    for idx, n in enumerate(proofs):
        pos[n["id"]] = {"x": 200.0 + idx * 265.0, "y": 152.0}

    card_w, card_h = 640, 290
    gap_x, gap_y = 40, 45
    for idx, pid in enumerate(entropy_papers):
        row = idx // 4
        col = idx % 4
        zx = 60 + col * (card_w + gap_x)
        zy = 275 + row * (card_h + gap_y)
        pmeta = PAPERS[pid]
        zones.append({
            "id": f"ZONE-{pid}",
            "paper": pid,
            "series": "Entropy",
            "title": f"{pid} — {pmeta['title']}",
            "difficulty": pmeta["difficulty"],
            "x": zx,
            "y": zy,
            "w": card_w,
            "h": card_h,
        })
        pnodes = by_paper[pid]
        for j, n in enumerate(pnodes):
            if len(pnodes) == 3:
                offsets = [(175, 115), (465, 115), (320, 225)]
                ox, oy = offsets[j]
            else:
                ox = 175 + j * 290
                oy = 165
            pos[n["id"]] = {"x": float(zx + ox), "y": float(zy + oy)}

    huff_base_y = 275 + 2 * (card_h + gap_y) + 45
    for idx, pid in enumerate(huffman_papers):
        row = idx // 4
        col = idx % 4
        zx = 60 + col * (card_w + gap_x)
        zy = huff_base_y + row * (card_h + gap_y)
        pmeta = PAPERS[pid]
        zones.append({
            "id": f"ZONE-{pid}",
            "paper": pid,
            "series": "Huffman",
            "title": f"{pid} — {pmeta['title']}",
            "difficulty": pmeta["difficulty"],
            "x": zx,
            "y": zy,
            "w": card_w,
            "h": card_h,
        })
        pnodes = by_paper[pid]
        for j, n in enumerate(pnodes):
            if len(pnodes) == 3:
                offsets = [(175, 115), (465, 115), (320, 225)]
                ox, oy = offsets[j]
            elif len(pnodes) == 2:
                offsets = [(175, 165), (465, 165)]
                ox, oy = offsets[j]
            else:
                ox, oy = (320, 165)
            pos[n["id"]] = {"x": float(zx + ox), "y": float(zy + oy)}

    return pos, zones


@lru_cache(maxsize=1)
def build_graph() -> dict:
    """Assemble, enrich, validate, and return the complete English map payload."""
    friendly_all = {**FRIENDLY_PROOFS, **FRIENDLY_ENTROPY, **FRIENDLY_HUFFMAN}

    all_nodes: list[dict] = []
    seen_ids: set[str] = set()

    for raw in (*PROOF_PILLARS, *ENTROPY_NODES, *HUFFMAN_NODES):
        nid = raw["id"]
        if nid in seen_ids:
            raise ValueError(f"Duplicate node id: {nid}")
        seen_ids.add(nid)

        node = dict(raw)
        # Drop legacy spoken proof_dialogue key so proof tab stays strictly interactive text-only
        node.pop("proof_dialogue", None)

        pmeta = PAPERS.get(node["paper"])
        if pmeta:
            node["paper_title"] = pmeta["title"]
            node["pdf_rel"] = pmeta["pdf_rel"]
            node["github_pdf_url"] = f"{GITHUB_REPO_BASE}/{pmeta['pdf_rel']}"
            node["py_peak_ms"] = pmeta["py_peak_ms"]
            node["rs_peak_ms"] = pmeta["rs_peak_ms"]
            node["speedup"] = pmeta["speedup"]
            node["scale_constraint"] = pmeta["scale_constraint"]
            node["applications"] = pmeta["applications"]
            node["paper_definitions"] = pmeta["definitions"]
        else:
            node["paper_title"] = "Cross-Paper Mathematical Proof Pillar"
            node["pdf_rel"] = None
            node["github_pdf_url"] = "https://github.com/roblar658/competitionTasks"
            node["py_peak_ms"] = None
            node["rs_peak_ms"] = None
            node["speedup"] = None
            node["scale_constraint"] = "Foundational proof method"
            node["applications"] = [
                "Unifies formal proofs across both the Entropy and Huffman IEEE technical papers."
            ]
            node["paper_definitions"] = []

        f_entry = friendly_all.get(nid)
        if not f_entry:
            raise ValueError(f"Missing friendly dialogue & proof guide entry for {nid}")

        node["explanation_dialogue"] = _enrich_turns(f_entry["explanation_dialogue"], prefix_tag="exp")
        node["interactive_qa"] = [
            {
                "index": qidx,
                "question": qa["question"],
                "turns": _enrich_turns(qa["turns"], prefix_tag=f"qa{qidx}"),
            }
            for qidx, qa in enumerate(f_entry["interactive_qa"])
        ]
        node["proof_overview"] = f_entry["proof_overview"]
        node["proof_step_guides"] = _enrich_step_guides(f_entry["proof_step_guides"])

        if len(node["proof_step_guides"]) != len(node.get("proof_steps", [])):
            raise ValueError(
                f"Proof step guide mismatch on {nid}: "
                f"{len(node['proof_steps'])} steps vs {len(node['proof_step_guides'])} guides"
            )

        all_nodes.append(node)

    valid_edges: list[dict] = []
    incoming: dict[str, list[dict]] = defaultdict(list)
    outgoing: dict[str, list[dict]] = defaultdict(list)
    for idx, e in enumerate(EDGES):
        src, dst = e["source"], e["target"]
        if src not in seen_ids or dst not in seen_ids:
            raise ValueError(f"Dangling edge: {src} -> {dst}")
        edge = {"id": f"E{idx:03d}", **e}
        valid_edges.append(edge)
        outgoing[src].append({"target": dst, "type": e["type"], "label": e["label"]})
        incoming[dst].append({"source": src, "type": e["type"], "label": e["label"]})

    for t in GUIDED_TOURS:
        for nid in t["nodes"]:
            if nid not in seen_ids:
                raise ValueError(f"Dangling node in tour {t['id']}: {nid}")

    layered_pos = _compute_layered_layout(all_nodes)
    swimlane_pos, paper_zones = _compute_paper_swimlane_layout(all_nodes)

    for n in all_nodes:
        nid = n["id"]
        n["pos_layered"] = layered_pos[nid]
        n["pos_swimlane"] = swimlane_pos[nid]
        n["incoming"] = incoming[nid]
        n["outgoing"] = outgoing[nid]
        n["degree"] = len(incoming[nid]) + len(outgoing[nid])

    counts = {
        "total_nodes": len(all_nodes),
        "theorems": sum(1 for n in all_nodes if n["kind"] == "theorem"),
        "lemmas": sum(1 for n in all_nodes if n["kind"] == "lemma"),
        "corollaries": sum(1 for n in all_nodes if n["kind"] == "corollary"),
        "proofs": sum(1 for n in all_nodes if n["kind"] == "proof"),
        "edges": len(valid_edges),
        "papers": len(PAPERS),
        "entropy_papers": sum(1 for p in PAPERS.values() if p["series"] == "Entropy"),
        "huffman_papers": sum(1 for p in PAPERS.values() if p["series"] == "Huffman"),
        "proof_steps": sum(len(n["proof_steps"]) for n in all_nodes),
    }

    return {
        "meta": {
            "title": "Entropy & Huffman — Interactive Theorem, Lemma & Proof Map",
            "source_repo": "https://github.com/roblar658/competitionTasks",
            "local_repo": LOCAL_REPO_ROOT,
            "counts": counts,
        },
        "papers": PAPERS,
        "voice_cast": VOICE_CAST,
        "delivery_styles": DELIVERY_STYLES,
        "nodes": all_nodes,
        "edges": valid_edges,
        "paper_zones": paper_zones,
        "tours": GUIDED_TOURS,
    }


def get_node_by_id(node_id: str) -> dict | None:
    graph = build_graph()
    for n in graph["nodes"]:
        if n["id"] == node_id:
            return n
    return None
