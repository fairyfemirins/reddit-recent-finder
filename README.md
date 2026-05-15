# Reddit Recent Finder

A lightweight tool to help users rediscover recent Reddit posts they saw but didn’t save or upvote. Uses Reddit’s API to index posts and allows searching by keywords, subreddits, or timeframes.

## Problem
Users often struggle to rediscover Reddit posts they saw recently but didn’t save or upvote. Manual searching is time-consuming and unreliable.

## Solution
A CLI tool that:
1. Fetches recent posts from specified subreddits.
2. Indexes posts by keywords, subreddit, and timestamp.
3. Allows users to search for posts using natural language queries.

## Features
- Search recent posts by keywords, subreddit, or timeframe.
- Lightweight and fast (no GUI, minimal dependencies).
- Open-source and privacy-focused (no tracking or data collection).

## Prerequisites
1. **Reddit API Credentials**:
   - Go to [Reddit App Preferences](https://www.reddit.com/prefs/apps).
   - Click "Create App" or "Create Another App".
   - Select "script" type, fill in the details, and note your `client_id` and `client_secret`.

## Installation
```bash
pip install reddit-recent-finder
```

## Configuration
Set your Reddit API credentials as environment variables:
```bash
export REDDIT_CLIENT_ID="your_client_id"
export REDDIT_CLIENT_SECRET="your_client_secret"
```

## Usage
```bash
# Search for posts about "AI" in r/MachineLearning from the last 24 hours
reddit-recent-finder --subreddit MachineLearning --query "AI" --hours 24
```

## Example Output
```
Fetching recent posts from r/MachineLearning...
Indexing 50 posts...
Searching for 'AI'...

Title: Advancements in AI for 2026
Subreddit: r/machinelearning
URL: https://reddit.com/r/MachineLearning/comments/1
Posted: 2026-05-15 00:38:35

Title: How to fine-tune LLMs for AI applications
Subreddit: r/machinelearning
URL: https://reddit.com/r/MachineLearning/comments/2
Posted: 2026-05-14 21:38:35
```

## Technical Architecture
- **Language**: Python (for simplicity and portability).
- **Data Source**: Reddit API (PRAW library).
- **Search**: SQLite for local indexing and fast queries.
- **CLI**: `click` for command-line arguments.

## License
MIT