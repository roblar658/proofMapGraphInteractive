#!/usr/bin/env python3
"""Batch pre-generator for caching friendly everyday Explanation Dialogues locally.

(Proof steps are interactive text-only guides — no proof audio is generated.)

Usage:
    python pregenerate_audio.py                # Pre-generate flagship nodes
    python pregenerate_audio.py --all          # Pre-generate all 60 nodes
    python pregenerate_audio.py --engine studio_tts --all
"""

from __future__ import annotations

import argparse
import asyncio
import time

from data.graph_builder import build_graph
from tts_engine import EngineChoice, tts_engine

FLAGSHIP_NODES = [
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
]


async def run_batch(node_ids: list[str], engine: EngineChoice, concurrency: int) -> None:
    sem = asyncio.Semaphore(concurrency)
    graph = build_graph()
    node_map = {n["id"]: n for n in graph["nodes"]}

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
    parser.add_argument("--all", action="store_true", help="Pre-generate all 60 nodes")
    parser.add_argument("--engine", default="auto", choices=["auto", "studio_tts", "cloud_tts", "standard_tts"])
    parser.add_argument("--concurrency", type=int, default=6)
    args = parser.parse_args()

    graph = build_graph()
    ids = [n["id"] for n in graph["nodes"]] if args.all else FLAGSHIP_NODES
    asyncio.run(run_batch(ids, args.engine, args.concurrency))


if __name__ == "__main__":
    main()
