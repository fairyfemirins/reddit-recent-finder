from setuptools import setup, find_packages

setup(
    name="reddit-recent-finder",
    version="0.1.0",
    description="A lightweight tool to rediscover recent Reddit posts by keywords, subreddit, or timeframe.",
    author="Femirins",
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "praw>=7.0.0",
        "whoosh>=2.7.4",
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "reddit-recent-finder=reddit_recent_finder.cli:main",
        ],
    },
)