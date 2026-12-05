class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sfreq={}
        tfreq={}
        for c in s:
            sfreq[c]=sfreq.get(c,0)+1
        for c in t:
            tfreq[c]=tfreq.get(c,0)+1
        return sfreq==tfreq                 