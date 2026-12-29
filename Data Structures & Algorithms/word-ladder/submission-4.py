class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        if endWord not in wordList:
            return 0

        def count_differences(w1, w2):
            diffs = 0
            for c1, c2 in zip(w1, w2):
                if c1 != c2:
                    diffs += 1
                if diffs >= 2:
                    return False
            return True

        visited = set()
        adjMap = defaultdict(list)
        words = wordList.copy()
        words.extend([beginWord])

        for i in range(len(words)):
            for j in range(i + 1, len(words)):
                if count_differences(words[i], words[j]):
                    adjMap[words[i]].append(words[j])
                    adjMap[words[j]].append(words[i])
        
        

        def bfs(start_word):
            q = collections.deque()
            q.append((start_word, 1))
            visited.add(start_word)
            while q:
                cur_word, distance = q.popleft()

                if cur_word == endWord:
                    return distance

                for nei in adjMap[cur_word]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append((nei, distance + 1))
            return 0

        return bfs(beginWord)
                
