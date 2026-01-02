class node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.h = 0
        self.g = 0
        self.f = 0
        
    def calculateHeuristic(self, goal_position):
        self.h = abs(self.position[0] - goal_position[0]) + abs(self.position[1] - goal_position[1])
    def calculateAValue(self):
        self.f= self.g+self.h    
    def __eq__(self, other):
        if not isinstance(other, node):
            return NotImplemented
        return self.position == other.position