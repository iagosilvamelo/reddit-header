# Fetch Reddit Posts Directive

## Goal
Fetch the most recent posts from specific subreddits (r/n8n, r/automation) and extract the top posts based on engagement (score + comments).

## Inputs
- **Subreddits**: `n8n`, `automation`
- **Fetch Limit**: 100 posts (newest)
- **Top Count**: 5 posts per subreddit

## Tools/Scripts
- `execution/fetch_reddit_posts.py`

## Environment Variables
The following variables must be set in `.env`:
- `REDDIT_CLIENT_ID`
- `REDDIT_CLIENT_SECRET`
- `REDDIT_USER_AGENT`

## Outputs
- `.tmp/top_reddit_posts.json`: A JSON file containing the top 5 posts from each subreddit.

## Process
1.  Authenticate with Reddit API using PRAW.
2.  Iterate through each target subreddit.
3.  Fetch the 100 newest posts.
4.  Calculate an engagement score (`score + num_comments`).
5.  Sort by engagement (descending).
6.  Select the top 5 posts.
7.  Save the results to the output file.
