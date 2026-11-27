#!/usr/bin/python3
"""Recursively counts keywords in the titles of a subreddit's hot posts."""
import requests


def print_counts(word_list, tokens):
    """Print keyword counts sorted by count (desc), then alphabetically."""
    words = list(map(str.lower, word_list))
    results = map(lambda w: (w, tokens.count(w) * words.count(w)),
                  set(words))
    results = filter(lambda r: r[1] > 0, results)
    results = sorted(results, key=lambda r: (-r[1], r[0]))
    if results:
        print("\n".join(map(lambda r: "{}: {}".format(r[0], r[1]),
                            results)))


def count_words(subreddit, word_list, after=None, tokens=None):
    """Collect every hot post title recursively, then print the counts."""
    if tokens is None:
        tokens = []
    url = "https://www.reddit.com/r/{}/hot.json?limit=100".format(subreddit)
    if after:
        url = "{}&after={}".format(url, after)
    headers = {"User-Agent": "linux:alu.api_advanced:v1.0 (by /u/alu_student)"}
    response = requests.get(url, headers=headers, allow_redirects=False)
    if response.status_code != 200:
        if after is not None:
            print_counts(word_list, tokens)
        return
    data = response.json().get("data", {})
    titles = map(lambda p: p.get("data").get("title", ""),
                 data.get("children", []))
    tokens = tokens + " ".join(titles).lower().split()
    after = data.get("after")
    if after is None:
        print_counts(word_list, tokens)
        return
    count_words(subreddit, word_list, after, tokens)
