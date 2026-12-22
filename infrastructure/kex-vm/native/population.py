"""Keddeh word population: one-origin addresses, shared vocabulary, full-state continuation.
Experimental implementation; original v4 crossing law retained.
"""
import json,zlib,re,struct,sys
from math import lcm
from array import array
from kex_v4_software_loadout import SINGULARITY_GRID
class Population:
    def __init__(self,matrix):
        if not matrix: raise ValueError("Root matrix required")
        self.matrix=list(matrix)
        self.words=[]
        self.index={}
        self.addresses=array("I")
        self.period=lcm(len(self.matrix),9)
        self.crossings=tuple(self.matrix[i%len(self.matrix)]*SINGULARITY_GRID[i%9] for i in range(self.period)) if self.period<=1000000 else None
    def populate(self,text):
        for match in re.finditer(r"\s+|[^\s]+",text):
            word=match.group()
            address=self.index.get(word)
            if address is None:
                self.words.append(word)
                address=len(self.words)
                self.index[word]=address
            self.addresses.append(address)
    def resolve(self,position):
        if not 1<=position<=len(self.addresses): raise IndexError(position)
        return self.words[self.addresses[position-1]-1]
    def crossing(self,position):
        if not 1<=position<=len(self.addresses): raise IndexError(position)
        return self.crossings[position%self.period] if self.crossings is not None else self.matrix[position%len(self.matrix)]*SINGULARITY_GRID[position%9]
    def text(self):
        return "".join(self.words[a-1] for a in self.addresses)
    def seed(self):
        # Carries the actual vocabulary, population, matrix and state, not a digest.
        return zlib.compress(json.dumps({"version":1,"matrix":self.matrix,"words":self.words,"addresses":list(self.addresses)},ensure_ascii=False,separators=(",",":")).encode())
    @classmethod
    def rehydrate(cls,seed):
        s=json.loads(zlib.decompress(seed))
        if s["version"]!=1: raise ValueError("Unsupported seed")
        p=cls(s["matrix"])
        p.words=s["words"]
        p.index={w:i+1 for i,w in enumerate(p.words)}
        if len(p.index)!=len(p.words) or any(not 1<=a<=len(p.words) for a in s["addresses"]): raise ValueError("Invalid population")
        p.addresses=array("I",s["addresses"])
        return p
