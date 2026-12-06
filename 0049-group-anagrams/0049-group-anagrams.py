class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ana=defaultdict(list)
        for word in strs:
            key="".join(sorted(word))
            ana[key].append(word)
        return list(ana.values()) 