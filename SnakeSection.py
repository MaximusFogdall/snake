class SnakeSection():
    def __init__(self, length, direction, start):
        self.length = length
        self.direction = direction
        self.start = start

    def MoveTail(self):
        self.length = self.length - 1
        if self.direction == 1:
            self.start[0] += 1

        if self.direction == 4:
            self.start[1] += 1

        if self.direction == 3:
            self.start[0] -= 1

        if self.direction == 2:
            self.start[1] -= 1

    def Grow(self):
        self.length = self.length + 1
        if self.direction == 1:
            self.start[0] -= 1
    
        if self.direction == 4:
            self.start[1] -= 1
    
        if self.direction == 3:
            self.start[0] += 1
    
        if self.direction == 2:
            self.start[1] += 1

    def MoveHead(self):
        self.length += 1

    def GetHead(self):
        head = self.start.copy()
        if self.direction == 1:
            head[0] += self.length

        if self.direction == 4:
            head[1] += self.length

        if self.direction == 3:
            head[0] -= self.length

        if self.direction == 2:
            head[1] -= self.length
            
        return head