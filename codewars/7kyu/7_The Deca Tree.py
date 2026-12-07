class Tree:
    def __init__(self,trunks):
        self.trunks=trunks
        self.branches=trunks*10
        self.twigs=trunks*100
        self.leaves=trunks*1000
    
    def chop_trunk(self,n):
        self.trunks=max(0,self.trunks-n)
        self.branches=max(0,self.branches-n*10)
        self.twigs=max(0,self.twigs-n*100)
        self.leaves=max(0,self.leaves-n*1000)
        
    def chop_branch(self,n):
        self.branches=max(0,self.branches-n)
        self.twigs=max(0,self.twigs-n*10)
        self.leaves=max(0,self.leaves-n*100)
        
    def chop_twig(self,n):
        self.twigs=max(0,self.twigs-n)
        self.leaves=max(0,self.leaves-n*10)
        
    def chop_leaf(self,n):
        self.leaves=max(0,self.leaves-n)
        
    def describe(self):
        return f"This tree has {self.trunks} trunks, {self.branches} branches, {self.twigs} twigs and {self.leaves} leaves."