"""Find cited excerpts in a local travel-policy collection."""
import argparse
import json
import re
import sqlite3
from contextlib import closing
from pathlib import Path


def search(policies, question, limit=3):
    terms = dict.fromkeys(re.findall(r"[^\W_]+", question.casefold()))
    if not terms:
        return []
    query = " OR ".join(f'"{term}"' for term in terms)
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("CREATE VIRTUAL TABLE policies USING fts5(id UNINDEXED, title, text)")
        db.executemany(
            "INSERT INTO policies VALUES (:id, :title, :text)", policies
        )
        return db.execute(
            """SELECT id, title, text FROM policies
               WHERE policies MATCH ?
               ORDER BY bm25(policies, 0, 2, 1), id
               LIMIT ?""",
            (query, limit),
        ).fetchall()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question", help="Words to look up")
    parser.add_argument(
        "--policies", type=Path, default=Path(__file__).with_name("policies.json")
    )
    args = parser.parse_args()
    try:
        policies = json.loads(args.policies.read_text(encoding="utf-8"))
        if not isinstance(policies, list) or any(
            not isinstance(row, dict)
            or any(not isinstance(row.get(key), str) or not row[key].strip()
                   for key in ("id", "title", "text"))
            for row in policies
        ):
            raise ValueError("Expected a list of policies with nonempty id, title and text.")
        if len({row["id"] for row in policies}) != len(policies):
            raise ValueError("Policy IDs must be unique.")
        matches = search(policies, args.question)
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(2, f"Error: {exc}\n")
    if not matches:
        print("No matching policy found.")
    for policy_id, title, excerpt in matches:
        print(f"[{policy_id}] {title}: {excerpt}")


if __name__ == "__main__":
    main()
