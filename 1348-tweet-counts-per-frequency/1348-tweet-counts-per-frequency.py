
from collections import defaultdict
from bisect import bisect_left

class TweetCounts:

    def __init__(self):
        self.tweets = defaultdict(list)

    def recordTweet(self, tweetName: str, time: int) -> None:
        self.tweets[tweetName].append(time)

    def getTweetCountsPerFrequency(
        self, freq: str, tweetName: str,
        startTime: int, endTime: int
    ) -> list[int]:

        # Convert frequency into seconds
        frequency = {
            "minute": 60,
            "hour": 3600,
            "day": 86400
        }

        interval = frequency[freq]

        # Calculate number of time chunks
        size = (endTime - startTime) // interval + 1

        result = [0] * size

        # Get and sort timestamps
        times = sorted(self.tweets[tweetName])

        # Find the first timestamp >= startTime
        i = bisect_left(times, startTime)

        # Count tweets in each time chunk
        while i < len(times) and times[i] <= endTime:
            index = (times[i] - startTime) // interval
            result[index] += 1
            i += 1

        return result
