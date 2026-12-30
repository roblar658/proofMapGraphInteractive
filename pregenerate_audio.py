#!/usr/bin/env python3
"""Batch pre-generator for caching friendly everyday Explanation Dialogues locally.

Usage:
    python pregenerate_audio.py                           # Pre-generate flagship nodes (both domains)
    python pregenerate_audio.py --domain fourier_fft      # Pre-generate Fourier & FFT flagships
    python pregenerate_audio.py --domain all --all        # Pre-generate all 181 nodes
"""

from __future__ import annotations

import argparse
import asyncio
import time

from data.graph_builder import DOMAIN_ORDER, build_graph
from tts_engine import EngineChoice, tts_engine

FLAGSHIP_BY_DOMAIN = {
    "entropy_huffman": [
        "M17-T1",
        "M18-T3",
        "M01-T1",
        "M01-L1",
        "M02-T1",
        "M17-T2",
        "E19-T1",
        "E19-T3",
        "XM07-T2",
        "XH07-T2",
        "V02-T1",
        "V19-T1",
        "XH08-T1",
        "PRF-LOG-INEQ",
    ],
    "fourier_fft": [
        "FE01-T1",
        "FE05-T1",
        "FE11-T1",
        "FE14-T1",
        "FM03-T1",
        "FM20-T1",
        "FH01-T1",
        "FE02-T1",
        "FE10-T1",
        "FM01-T1",
        "FM02-T1",
        "FM08-T1",
        "FH04-T1",
        "FPRF-ORTHO",
    ],
}


async def run_batch(node_ids: list[str], engine: EngineChoice, concurrency: int) -> None:
    sem = asyncio.Semaphore(concurrency)
    node_map: dict[str, dict] = {}
    for dom in DOMAIN_ORDER:
        for n in build_graph(dom)["nodes"]:
            node_map[n["id"]] = n

    tasks: list[tuple[str, int]] = []
    for nid in node_ids:
        node = node_map.get(nid)
        if not node:
            continue
        for idx in range(len(node.get("explanation_dialogue", []))):
            tasks.append((nid, idx))

    t0 = time.time()
    done = 0
    failed = 0

    async def worker(nid: str, idx: int) -> None:
        nonlocal done, failed
        async with sem:
            try:
                path, _, used = await tts_engine.synthesize_turn(nid, idx, engine)
                done += 1
                print(f"  [{done:3d}/{len(tasks)}] {nid} exp[{idx}] ({used}) -> {path.name}", flush=True)
            except Exception as exc:
                failed += 1
                print(f"  [ERR] {nid} exp[{idx}]: {exc}", flush=True)

    await asyncio.gather(*(worker(nid, idx) for nid, idx in tasks))
    print(f"\nDone! {done} clips generated/cached ({failed} errors) in {time.time() - t0:.1f}s.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--domain", default="all", choices=["all", *DOMAIN_ORDER])
    parser.add_argument("--all", action="store_true", help="Pre-generate every node in selected domain(s)")
    parser.add_argument("--engine", default="auto", choices=["auto", "studio_tts", "cloud_tts", "standard_tts"])
    parser.add_argument("--concurrency", type=int, default=6)
    args = parser.parse_args()

    doms = list(DOMAIN_ORDER) if args.domain == "all" else [args.domain]
    ids: list[str] = []
    for dom in doms:
        if args.all:
            ids.extend(n["id"] for n in build_graph(dom)["nodes"])
        else:
            ids.extend(FLAGSHIP_BY_DOMAIN[dom])
    asyncio.run(run_batch(ids, args.engine, args.concurrency))


if __name__ == "__main__":
    main()
