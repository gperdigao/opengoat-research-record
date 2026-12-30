"""Recount the dated index offline. Inspect linked OpenGoat records for live credit."""
import csv
import re
from collections import Counter
from pathlib import Path


def main():
    tasks = set()
    publications = set()
    sessions = Counter()
    with Path(__file__).with_name("evidence.csv").open(encoding="utf-8", newline="") as stream:
        for line, row in enumerate(csv.DictReader(stream), start=2):
            task = row["opengoat_task"]
            paper = row["publication"]
            if not re.fullmatch(r"https://opengoat\.com/c/rd/t/[0-9a-f]{64}", task):
                raise ValueError(f"Invalid task URL on line {line}")
            if task in tasks:
                raise ValueError(f"Duplicate task on line {line}")
            if not re.fullmatch(r"https://(?:pmc\.ncbi\.nlm\.nih\.gov/articles/PMC\d+|pubmed\.ncbi\.nlm\.nih\.gov/\d+)/?", paper):
                raise ValueError(f"Invalid publication URL on line {line}")
            if row["result_account"] != "gperdigao":
                raise ValueError(f"Unexpected account on line {line}")
            tasks.add(task)
            publications.add(paper)
            sessions[row["session_date"]] += 1
    for date, count in sorted(sessions.items()):
        print(f"{date}  {count} tasks")
    print(f"{len(tasks)} distinct tasks, {len(publications)} publication URLs")


if __name__ == "__main__":
    main()
