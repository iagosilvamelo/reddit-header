import praw
import os
import json
from dotenv import load_dotenv

def main():
    load_dotenv()
    
    client_id = os.getenv("REDDIT_CLIENT_ID")
    client_secret = os.getenv("REDDIT_CLIENT_SECRET")
    user_agent = os.getenv("REDDIT_USER_AGENT", "script:wrapper:v1.0 (by /u/auto)")

    if not client_id or not client_secret:
        print("Error: REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET not found in .env")
        return

    try:
        reddit = praw.Reddit(
            client_id=client_id,
            client_secret=client_secret,
            user_agent=user_agent
        )
        
        # Validate read-only mode
        print(f"Authenticated as read-only: {reddit.read_only}")

    except Exception as e:
        print(f"Failed to authenticate: {e}")
        return

    subreddits = ["n8n", "automation"]
    fetch_limit = 100
    top_count = 5
    results = {}

    for sub_name in subreddits:
        print(f"Fetching posts from r/{sub_name}...")
        try:
            subreddit = reddit.subreddit(sub_name)
            posts = []
            
            # Fetch new posts
            for post in subreddit.new(limit=fetch_limit):
                posts.append({
                    "id": post.id,
                    "title": post.title,
                    "url": post.url,
                    "score": post.score,
                    "num_comments": post.num_comments,
                    "created_utc": post.created_utc,
                    "selftext": post.selftext[:500] + "..." if len(post.selftext) > 500 else post.selftext,
                    "engagement": post.score + post.num_comments,
                    "subreddit": sub_name
                })
            
            # Sort by engagement and take top N
            sorted_posts = sorted(posts, key=lambda x: x['engagement'], reverse=True)
            top_posts = sorted_posts[:top_count]
            
            results[sub_name] = top_posts
            print(f"Found {len(top_posts)} top posts for r/{sub_name}")

        except Exception as e:
            print(f"Error fetching from r/{sub_name}: {e}")

    # Ensure .tmp directory exists
    os.makedirs(".tmp", exist_ok=True)
    
    output_file = ".tmp/top_reddit_posts.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    
    print(f"Successfully saved top posts to {output_file}")

if __name__ == "__main__":
    main()
