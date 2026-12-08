import time
import tracemalloc
from pathlib import Path

from prozorro_monitor.sources.json_file import read_rows_jsonl

path = Path("data/large.jsonl")

for lazy in (True, False):
    tracemalloc.start()
    t0 = time.perf_counter()

    rows = read_rows_jsonl(path) if lazy else list(read_rows_jsonl(path))
    total = sum(1 for _ in rows)

    elapsed = time.perf_counter() - t0
    peak = tracemalloc.get_traced_memory()[1] / 1024 / 1024

    tracemalloc.stop()

    mode = "генератор" if lazy else "список"

    print(f"Режим: {mode}")
    print(f"Кількість записів: {total}")
    print(f"Час виконання: {elapsed:.4f} с")
    print(f"Пікове використання пам'яті: {peak:.2f} МБ")
    print()
