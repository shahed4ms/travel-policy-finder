# Travel Policy Finder

Search short travel policies from the terminal and get excerpts with source IDs.
The included policy collection is synthetic and serves as a demo.

## Skills

Python CLI design and SQLite full-text retrieval with weighted BM25 ranking.

## Run it

Use Python 3.9 or later with an FTS5-enabled SQLite build. No Python packages
are required. From the repository root, run:

```sh
python3 policy_finder.py "hotel receipts"
python3 -m unittest -v
```

Sample output:

```text
[TR-01] Hotel receipts: Submit an itemized hotel invoice within 14 days of the trip.
```

To use another collection, pass `--policies path/to/policies.json`. Use a JSON
array of objects with unique string IDs and nonempty titles and text.

## Limitations

Ranking uses word matches, so synonyms and misspellings can yield no results.
The index is rebuilt per invocation and the CLI prints up to three excerpts.
The CLI retrieves source text and does not generate answers.

## Resume bullet

Built a Python CLI that retrieves and ranks policy excerpts with SQLite FTS5
and cites stable policy IDs. Verified the CLI on synthetic policies and tested
that operator-like input returns no unrelated records.
