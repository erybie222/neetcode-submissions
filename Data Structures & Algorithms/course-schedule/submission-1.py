class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = {i : [] for i in range(numCourses)}
        visitSet = set()

        for c1, c2 in prerequisites:
            preMap[c1].append(c2)


        
        def dfs(course):
            if course in visitSet:
                return False
            if preMap[course] == []:
                return True

            visitSet.add(course)
            for pre in preMap[course]:
                if not dfs(pre):
                    return False
            visitSet.remove(course)
            preMap[course] = []
            return True
            
        for c in range(numCourses):
            if not dfs(c):
                return False

        return True
            
            
