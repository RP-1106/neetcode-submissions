from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxheap = [-ct for ct in count.values()]
        heapq.heapify(maxheap)
        queue = deque()  #[-cnt, idle time]
        t=0

        while queue or maxheap:
            t+=1
            if maxheap:
                highest_count = 1 + heapq.heappop(maxheap)
                if highest_count<0:
                    queue.append([highest_count, t+n ])

            if queue and queue[0][1]==t:
                task = queue.popleft()[0]
                heapq.heappush(maxheap, task)
        return t



