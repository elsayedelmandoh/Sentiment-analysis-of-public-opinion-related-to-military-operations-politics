"""Public world-news feeds. Headlines only: no platform API, no scraping of posts.

The proposal is about public opinion on social media. Social platforms need API access
this build does not have, so the corpus is what the open web publishes: world-news
headlines from eight outlets, which is the closest public, quotable, reproducible
substitute.
"""

FEEDS = [
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml"),
    ("BBC World", "https://feeds.bbci.co.uk/news/world/rss.xml"),
    ("New York Times World", "https://rss.nytimes.com/services/xml/rss/nyt/World.xml"),
    ("NPR World", "https://feeds.npr.org/1004/rss.xml"),
    ("France 24", "https://www.france24.com/en/rss"),
    ("Sky News World", "https://feeds.skynews.com/feeds/rss/world.xml"),
    ("CBS World", "https://www.cbsnews.com/latest/rss/world"),
    ("Euronews", "https://www.euronews.com/rss?level=theme&name=news"),
]
