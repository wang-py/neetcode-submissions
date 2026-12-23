import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        i = len(self.tweets[userId]) - 1
        most_recent = []
        if self.tweets[userId]:
            time, tweet = self.tweets[userId][i]
            entry = (time, tweet, userId, i)
            heapq.heappush_max(most_recent, entry)
        for follow in self.follows[userId]:
            j = len(self.tweets[follow]) - 1
            if self.tweets[follow]:
                time, tweet = self.tweets[follow][j]
                entry = (time, tweet, follow, j)
                heapq.heappush_max(most_recent, entry)
        
        res = []
        while len(res) < 10 and most_recent:
            time, recent_tweet, author, index = heapq.heappop_max(most_recent)
            res.append(recent_tweet)
            if index > 0:
                time, next_recent = self.tweets[author][index - 1]
                heapq.heappush_max(most_recent, (time, next_recent, author, index - 1))
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)