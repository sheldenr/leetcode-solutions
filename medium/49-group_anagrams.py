from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)

        for word in strs:
            freq_map = [0] * 26
            for char in word:
                freq_map[ord(char) - ord("a")] += 1
            groups[tuple(freq_map)].append(word)

        return list(groups.values())
