class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        seen = {}
        ball = {}
        a = "balloon"
        for i in range(len(a)):
            if ball.get(a[i]) is not None:
                ball[a[i]] += 1
            else:
                ball[a[i]] = 1
        print(ball)
        for i in range(len(text)):
            if seen.get(text[i]) is not None:
                seen[text[i]] += 1
            else:
                seen[text[i]] = 1

        count = float("inf")
        for key, val in ball.items():
            temp = seen.get(key, 0) // val
            count = min(count, temp)

        print(seen)
        return count
