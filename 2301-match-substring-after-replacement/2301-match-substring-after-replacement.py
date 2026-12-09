
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        # Build allowed replacement mappings
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()
            graph[old].add(new)

        n, m = len(s), len(sub)

        # Check every possible substring
        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] not in graph or s[i + j] not in graph[sub[j]]:
                    match = False
                    break

            if match:
                return True

        return False
