import click
import praw
import sqlite3
from datetime import datetime, timedelta, UTC
import os

# Initialize Reddit API client
reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    user_agent="reddit-recent-finder/0.1.0 (by /u/Femirins)",
)


def init_db():
    if os.path.exists("reddit_posts.db"):
        os.remove("reddit_posts.db")
    conn = sqlite3.connect("reddit_posts.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE posts (
            title TEXT,
            subreddit TEXT,
            url TEXT,
            created TEXT,
            content TEXT
        )
    """)
    conn.commit()
    return conn


def fetch_recent_posts(subreddit, hours=24):
    subreddit = reddit.subreddit(subreddit)
    posts = []
    time_threshold = datetime.now(UTC) - timedelta(hours=hours)
    
    for submission in subreddit.new(limit=1000):
        if datetime.fromtimestamp(submission.created_utc, UTC) < time_threshold:
            break
        posts.append({
            "title": submission.title,
            "subreddit": str(submission.subreddit),
            "url": submission.url,
            "created": datetime.fromtimestamp(submission.created_utc, UTC),
            "content": submission.selftext,
        })
    
    return posts


def index_posts(posts):
    conn = init_db()
    cursor = conn.cursor()
    
    for post in posts:
        cursor.execute("""
            INSERT INTO posts (title, subreddit, url, created, content)
            VALUES (?, ?, ?, ?, ?)
        """, (post["title"], post["subreddit"].lower(), post["url"], post["created"], post["content"]))
    
    conn.commit()
    conn.close()


def search_posts(query, subreddit=None):
    conn = sqlite3.connect("reddit_posts.db")
    cursor = conn.cursor()
    
    sql = "SELECT * FROM posts WHERE content LIKE ?"
    params = [f"%{query}%"]
    
    if subreddit:
        sql += " AND subreddit = ?"
        params.append(subreddit.lower())
    
    cursor.execute(sql, params)
    results = cursor.fetchall()
    conn.close()
    
    return [
        {
            "title": row[0],
            "subreddit": row[1],
            "url": row[2],
            "created": row[3],
            "content": row[4],
        }
        for row in results
    ]


@click.command()
@click.option("--subreddit", required=True, help="Subreddit to search (e.g., 'MachineLearning')")
@click.option("--query", required=True, help="Search query (e.g., 'AI')")
@click.option("--hours", default=24, help="Timeframe in hours (default: 24)")
def main(subreddit, query, hours):
    click.echo(f"Fetching recent posts from r/{subreddit}...")
    posts = fetch_recent_posts(subreddit, hours)
    
    click.echo(f"Indexing {len(posts)} posts...")
    index_posts(posts)
    
    click.echo(f"Searching for '{query}'...")
    results = search_posts(query, subreddit)
    
    if not results:
        click.echo("No results found.")
        return
    
    for result in results:
        click.echo(f"\nTitle: {result['title']}")
        click.echo(f"Subreddit: r/{result['subreddit']}")
        click.echo(f"URL: {result['url']}")
        click.echo(f"Posted: {result['created']}")


if __name__ == "__main__":
    main()