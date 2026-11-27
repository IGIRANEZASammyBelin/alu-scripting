#!/usr/bin/python3
"""Recursively queries the Reddit API for all hot post titles."""
import requests


def recurse(subreddit, hot_list=[], after=None):
    """Return a list of all hot post titles, or None if invalid."""
    url = "https://www.reddit.com/r/{}/hot.json?limit=100".format(subreddit)
    if after:
        url = "{}&after={}".format(url, after)
    headers = {"User-Agent": "linux:alu.api_advanced:v1.0 (by /u/alu_student)"}
    response = requests.get(url, headers=headers, allow_redirects=False)
    if response.status_code != 200:
        return hot_list if hot_list else None
    data = response.json().get("data", {})
    children = data.get("children", [])
    titles = hot_list + list(map(lambda p: p.get("data").get("title"),
                                 children))
    after = data.get("after")
    if after is None:
        return titles if titles else None
    return recurse(subreddit, titles, after)
