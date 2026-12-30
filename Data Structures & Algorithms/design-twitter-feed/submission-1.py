class Twitter:

    def __init__(self):
        self.count = 0
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        self.count -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        hp = []

        self.followMap[userId].add(userId)
        for followerId in self.followMap[userId]:
            if followerId in self.tweetMap:
                tweets = self.tweetMap[followerId]
                index = len(tweets) - 1
            
                heapq.heappush(hp, [tweets[index][0], tweets[index][1], followerId, index - 1])

        feed = []
        while hp and len(feed) < 10:
            count, tweetId, f, index = heapq.heappop(hp)
            feed.append(tweetId)

            if index >= 0:
                count, tweetId = self.tweetMap[f][index]
                heapq.heappush(hp, [count, tweetId, f, index - 1])
        return feed

        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
        
