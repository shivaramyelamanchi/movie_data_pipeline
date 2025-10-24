# src/run_pipeline.py
from src.etl import run
import sys

if __name__ == "__main__":
    limit = None
    if len(sys.argv) > 1:
        try:
            limit = int(sys.argv[1])
        except:
            limit = None
    run(limit=limit)
