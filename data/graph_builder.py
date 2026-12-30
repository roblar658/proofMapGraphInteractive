"""Validates and builds multi-domain English theorem-lemma-proof maps (Entropy & Huffman + Fourier & FFT)."""

from __future__ import annotations

from collections import defaultdict
from functools import lru_cache

from .entropy_nodes import ENTROPY_NODES
from .fft_nodes import FFT_NODES
from .fourier_nodes import FOURIER_NODES
from .fourier_papers_meta import FOURIER_FFT_PAPERS
from .fourier_proof_pillars import FOURIER_FFT_EDGES, FOURIER_FFT_TOURS, FOURIER_PROOF_PILLARS
from .friendly_entropy import FRIENDLY_ENTROPY
from .friendly_fft_a import FRIENDLY_FFT_A
from .friendly_fft_b import FRIENDLY_FFT_B
from .friendly_fourier_a import FRIENDLY_FOURIER_A
from .friendly_fourier_b import FRIENDLY_FOURIER_B
from .friendly_fourier_proofs import FRIENDLY_FOURIER_PROOFS
from .friendly_huffman import FRIENDLY_HUFFMAN
from .friendly_proofs import FRIENDLY_PROOFS
from .huffman_nodes import HUFFMAN_NODES
from .papers_meta import GITHUB_REPO_BASE, LOCAL_REPO_ROOT, PAPERS
from .proof_pillars import EDGES, GUIDED_TOURS, PROOF_PILLARS

DOMAIN_ORDER = ("entropy_huffman", "fourier_fft")

DOMAINS: dict[str, dict] = {
    "entropy_huffman": {
        "id": "entropy_huffman",
        "label": "Entropy & Huffman (17)",
        "title": "Entropy & Huffman — Theorem, Lemma & Proof Map",
        "series_pair": ("Entropy", "Huffman"),
        "series_buttons": [
            ("ALL", "All"),
            ("Entropy", "Entropy (7)"),
            ("Huffman", "Huffman (10)"),
            ("Proof", "Proofs (10)"),
        ],
        "default_node": "M17-T1",
    },
    "fourier_fft": {
        "id": "fourier_fft",
        "label": "Fourier & FFT (36)",
        "title": "Fourier & FFT — Theorem, Lemma & Proof Map",
        "series_pair": ("Fourier", "FFT"),
        "series_buttons": [
            ("ALL", "All"),
            ("Fourier", "Fourier (18)"),
            ("FFT", "FFT (18)"),
            ("Proof", "Proofs (10)"),
        ],
        "default_node": "FE01-T1",
    },
}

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


def _compute_eh_layered_layout(nodes: list[dict]) -> tuple[dict[str, dict[str, float]], list[dict]]:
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

    bands = [
        {"x1": 470, "y1": 60, "x2": 2170, "y2": 795, "series": "Entropy", "label": "ENTROPY SERIES (7 IEEE Papers: E19, XE08, M18, XM06, XM07, V16, XH07)"},
        {"x1": 470, "y1": 812, "x2": 2170, "y2": 1782, "series": "Huffman", "label": "HUFFMAN SERIES (10 IEEE Papers: XE09, XE10, M01, M02, M03, M17, XM08, V02, V19, XH08)"},
        {"x1": 42, "y1": 60, "x2": 338, "y2": 1530, "series": "Proof", "label": ""},
    ]
    return pos, bands


def _compute_ff_layered_layout(nodes: list[dict]) -> tuple[dict[str, dict[str, float]], list[dict]]:
    """Zero-overlap 5-column layered flow for 121 Fourier & FFT nodes (10 Proof + 56 Fourier + 55 FFT)."""
    pos: dict[str, dict[str, float]] = {}
    x_col = {0: 190.0, 1: 630.0, 2: 1090.0, 3: 1550.0, 4: 2010.0}

    proofs = [n for n in nodes if n["series"] == "Proof"]
    fourier = [n for n in nodes if n["series"] == "Fourier"]
    fft = [n for n in nodes if n["series"] == "FFT"]

    # Group Fourier & FFT by layer (1..4)
    f_by_l: dict[int, list[dict]] = defaultdict(list)
    for n in fourier:
        f_by_l[n["layer"]].append(n)
    fft_by_l: dict[int, list[dict]] = defaultdict(list)
    for n in fft:
        fft_by_l[n["layer"]].append(n)

    min_dy = 102.0  # > NODE_H (74) + 28px comfortable vertical breathing room
    f_max_col = max((len(v) for v in f_by_l.values()), default=1)
    f_top = 128.0
    f_bot = f_top + max(1, f_max_col - 1) * min_dy
    for layer, grp in f_by_l.items():
        step = (f_bot - f_top) / max(len(grp) - 1, 1)
        for idx, n in enumerate(grp):
            y = f_top + idx * step if len(grp) > 1 else (f_top + f_bot) / 2.0
            pos[n["id"]] = {"x": x_col[layer], "y": round(y, 1)}

    fft_max_col = max((len(v) for v in fft_by_l.values()), default=1)
    fft_top = f_bot + 170.0
    fft_bot = fft_top + max(1, fft_max_col - 1) * min_dy
    for layer, grp in fft_by_l.items():
        step = (fft_bot - fft_top) / max(len(grp) - 1, 1)
        for idx, n in enumerate(grp):
            y = fft_top + idx * step if len(grp) > 1 else (fft_top + fft_bot) / 2.0
            pos[n["id"]] = {"x": x_col[layer], "y": round(y, 1)}

    # Spread the 10 Fourier/FFT Proof Pillars evenly along the left column spanning both bands
    p_top = 240.0
    p_bot = fft_bot - 140.0
    p_step = (p_bot - p_top) / max(len(proofs) - 1, 1)
    for idx, n in enumerate(proofs):
        pos[n["id"]] = {"x": x_col[0], "y": round(p_top + idx * p_step, 1)}

    bands = [
        {
            "x1": 470,
            "y1": 60,
            "x2": 2170,
            "y2": round(f_bot + 62),
            "series": "Fourier",
            "label": "FOURIER SERIES (18 IEEE Papers: FE01–FE18, XE17, FM03–FM20, XM17, FH01–FH15, XH17)",
        },
        {
            "x1": 470,
            "y1": round(fft_top - 68),
            "x2": 2170,
            "y2": round(fft_bot + 62),
            "series": "FFT",
            "label": "FFT SERIES (18 IEEE Papers: FE02–FE16, XE18, FM01–FM14, XM18, FH04–FH19, XH18)",
        },
        {
            "x1": 42,
            "y1": 60,
            "x2": 338,
            "y2": round(fft_bot + 62),
            "series": "Proof",
            "label": "",
        },
    ]
    return pos, bands


def _place_nodes_in_card(pnodes: list[dict], zx: float, zy: float) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = {}
    k = len(pnodes)
    if k == 4:
        offsets = [(175, 112), (465, 112), (175, 224), (465, 224)]
    elif k == 3:
        offsets = [(175, 115), (465, 115), (320, 225)]
    elif k == 2:
        offsets = [(175, 165), (465, 165)]
    else:
        offsets = [(320, 165)]
    for j, n in enumerate(pnodes):
        ox, oy = offsets[min(j, len(offsets) - 1)]
        out[n["id"]] = {"x": float(zx + ox), "y": float(zy + oy)}
    return out


def _compute_paper_swimlane_layout(
    nodes: list[dict],
    papers_dict: dict[str, dict],
    series_a: str,
    series_b: str,
    paper_order_a: list[str],
    paper_order_b: list[str],
) -> tuple[dict[str, dict[str, float]], list[dict]]:
    pos: dict[str, dict[str, float]] = {}
    zones: list[dict] = []

    by_paper: dict[str, list[dict]] = defaultdict(list)
    for n in nodes:
        by_paper[n["paper"]].append(n)

    proofs = by_paper["PROOF"]
    zones.append({
        "id": "ZONE-PROOF",
        "paper": "PROOF",
        "series": "Proof",
        "title": f"{len(proofs)} Shared Proof Pillars",
        "difficulty": "Foundations",
        "x": 60,
        "y": 50,
        "w": max(2680, 180 + len(proofs) * 265),
        "h": 175,
    })
    for idx, n in enumerate(proofs):
        pos[n["id"]] = {"x": 200.0 + idx * 265.0, "y": 152.0}

    card_w, card_h = 640, 290
    gap_x, gap_y = 40, 45

    for idx, pid in enumerate(paper_order_a):
        row = idx // 4
        col = idx % 4
        zx = 60 + col * (card_w + gap_x)
        zy = 275 + row * (card_h + gap_y)
        pmeta = papers_dict[pid]
        zones.append({
            "id": f"ZONE-{pid}",
            "paper": pid,
            "series": series_a,
            "title": f"{pid} — {pmeta['title']}",
            "difficulty": pmeta["difficulty"],
            "x": zx,
            "y": zy,
            "w": card_w,
            "h": card_h,
        })
        pos.update(_place_nodes_in_card(by_paper[pid], zx, zy))

    rows_a = (len(paper_order_a) + 3) // 4
    base_b_y = 275 + rows_a * (card_h + gap_y) + 55
    for idx, pid in enumerate(paper_order_b):
        row = idx // 4
        col = idx % 4
        zx = 60 + col * (card_w + gap_x)
        zy = base_b_y + row * (card_h + gap_y)
        pmeta = papers_dict[pid]
        zones.append({
            "id": f"ZONE-{pid}",
            "paper": pid,
            "series": series_b,
            "title": f"{pid} — {pmeta['title']}",
            "difficulty": pmeta["difficulty"],
            "x": zx,
            "y": zy,
            "w": card_w,
            "h": card_h,
        })
        pos.update(_place_nodes_in_card(by_paper[pid], zx, zy))

    return pos, zones


@lru_cache(maxsize=4)
def build_graph(domain: str = "entropy_huffman") -> dict:
    """Assemble, enrich, validate, and return the complete map payload for a domain."""
    if domain not in DOMAINS:
        raise ValueError(f"Unknown domain: {domain}")

    if domain == "entropy_huffman":
        raw_nodes = (*PROOF_PILLARS, *ENTROPY_NODES, *HUFFMAN_NODES)
        raw_edges = EDGES
        tours = GUIDED_TOURS
        papers_dict = PAPERS
        friendly_all = {**FRIENDLY_PROOFS, **FRIENDLY_ENTROPY, **FRIENDLY_HUFFMAN}
        series_a, series_b = "Entropy", "Huffman"
        order_a = ["E19", "XE08", "M18", "XM06", "XM07", "V16", "XH07"]
        order_b = ["M17", "XE10", "XE09", "M01", "M02", "M03", "XM08", "V02", "V19", "XH08"]
    else:
        raw_nodes = (*FOURIER_PROOF_PILLARS, *FOURIER_NODES, *FFT_NODES)
        raw_edges = FOURIER_FFT_EDGES
        tours = FOURIER_FFT_TOURS
        papers_dict = FOURIER_FFT_PAPERS
        friendly_all = {
            **FRIENDLY_FOURIER_PROOFS,
            **FRIENDLY_FOURIER_A,
            **FRIENDLY_FOURIER_B,
            **FRIENDLY_FFT_A,
            **FRIENDLY_FFT_B,
        }
        series_a, series_b = "Fourier", "FFT"
        order_a = [pid for pid, p in FOURIER_FFT_PAPERS.items() if p["series"] == "Fourier"]
        order_b = [pid for pid, p in FOURIER_FFT_PAPERS.items() if p["series"] == "FFT"]

    all_nodes: list[dict] = []
    seen_ids: set[str] = set()

    for raw in raw_nodes:
        nid = raw["id"]
        if nid in seen_ids:
            raise ValueError(f"Duplicate node id in {domain}: {nid}")
        seen_ids.add(nid)

        node = dict(raw)
        node.pop("proof_dialogue", None)

        pmeta = papers_dict.get(node["paper"])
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
                f"Unifies formal proofs across both the {series_a} and {series_b} IEEE technical papers."
            ]
            node["paper_definitions"] = []

        f_entry = friendly_all.get(nid)
        if not f_entry:
            raise ValueError(f"Missing friendly dialogue & proof guide entry for {nid}")

        if f_entry.get("deep_explanation"):
            node["deep_explanation"] = f_entry["deep_explanation"]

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
    for idx, e in enumerate(raw_edges):
        src, dst = e["source"], e["target"]
        if src not in seen_ids or dst not in seen_ids:
            raise ValueError(f"Dangling edge in {domain}: {src} -> {dst}")
        edge = {"id": f"E{idx:03d}", **e}
        valid_edges.append(edge)
        outgoing[src].append({"target": dst, "type": e["type"], "label": e["label"]})
        incoming[dst].append({"source": src, "type": e["type"], "label": e["label"]})

    for t in tours:
        for nid in t["nodes"]:
            if nid not in seen_ids:
                raise ValueError(f"Dangling node in tour {t['id']}: {nid}")

    if domain == "entropy_huffman":
        layered_pos, layered_bands = _compute_eh_layered_layout(all_nodes)
    else:
        layered_pos, layered_bands = _compute_ff_layered_layout(all_nodes)

    swimlane_pos, paper_zones = _compute_paper_swimlane_layout(
        all_nodes, papers_dict, series_a, series_b, order_a, order_b
    )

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
        "papers": len(papers_dict),
        "series_a_papers": sum(1 for p in papers_dict.values() if p["series"] == series_a),
        "series_b_papers": sum(1 for p in papers_dict.values() if p["series"] == series_b),
        "proof_steps": sum(len(n["proof_steps"]) for n in all_nodes),
    }

    return {
        "domain": domain,
        "domain_info": DOMAINS[domain],
        "meta": {
            "title": DOMAINS[domain]["title"],
            "source_repo": "https://github.com/roblar658/competitionTasks",
            "local_repo": LOCAL_REPO_ROOT,
            "counts": counts,
        },
        "papers": papers_dict,
        "voice_cast": VOICE_CAST,
        "delivery_styles": DELIVERY_STYLES,
        "nodes": all_nodes,
        "edges": valid_edges,
        "layered_bands": layered_bands,
        "paper_zones": paper_zones,
        "tours": tours,
    }


def get_node_by_id(node_id: str) -> dict | None:
    """Lookup a node by ID across all available domains."""
    for dom in DOMAIN_ORDER:
        graph = build_graph(dom)
        for n in graph["nodes"]:
            if n["id"] == node_id:
                return n
    return None
