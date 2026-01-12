import Rhino.Geometry as rg
import math

class Pyramid:
    def __init__(self, baseFrame, width, length, height):
        self.BaseFrame = baseFrame
        self.Width = width
        self.Length = length
        self.Height = height

    def GetEdges(self):
        A = self.BaseFrame.Origin - self.BaseFrame.XAxis * 0.5 * self.Width + self.BaseFrame.YAxis * 0.5 * self.Length
        B = self.BaseFrame.Origin + self.BaseFrame.XAxis * 0.5 * self.Width + self.BaseFrame.YAxis * 0.5 * self.Length
        C = self.BaseFrame.Origin + self.BaseFrame.XAxis * 0.5 * self.Width - self.BaseFrame.YAxis * 0.5 * self.Length
        D = self.BaseFrame.Origin - self.BaseFrame.XAxis * 0.5 * self.Width - self.BaseFrame.YAxis * 0.5 * self.Length
        M = self.BaseFrame.Origin + self.BaseFrame.ZAxis * self.Height
        edges = []
        edges.append(rg.Line(A, B))
        edges.append(rg.Line(B, C))
        edges.append(rg.Line(C, D))
        edges.append(rg.Line(D, A))
        edges.append(rg.Line(A, M))
        edges.append(rg.Line(B, M))
        edges.append(rg.Line(C, M))
        edges.append(rg.Line(D, M))
        return edges

    def GetVolume(self):
        return self.Width * self.Height * self.Length / 3

    def ComputeDensity(self, mass):
        volume = self.GetVolume()
        return mass / volume;
    
    def Duplicate(self):  #so that duplicate does not afect the origial
        newPlane = rg.Plane(self.BaseFrame)  # makes a copy of the plane
        newPyramid = Pyramid(newPlane, self.Width, self.Length, self.Height)
        return newPyramid
    
    def GetSurfaceArea(self):
        A = self.BaseFrame.Origin - self.BaseFrame.XAxis * 0.5 * self.Width + self.BaseFrame.YAxis * 0.5 * self.Length
        B = self.BaseFrame.Origin + self.BaseFrame.XAxis * 0.5 * self.Width + self.BaseFrame.YAxis * 0.5 * self.Length
        C = self.BaseFrame.Origin + self.BaseFrame.XAxis * 0.5 * self.Width - self.BaseFrame.YAxis * 0.5 * self.Length
        D = self.BaseFrame.Origin - self.BaseFrame.XAxis * 0.5 * self.Width - self.BaseFrame.YAxis * 0.5 * self.Length
        M = self.BaseFrame.Origin + self.BaseFrame.ZAxis * self.Height

        base = rg.Brep.CreateFromCornerPoints(A, B, C, D, 0.001)
        base_area = rg.AreaMassProperties.Compute(base).Area

        faces = [
            rg.Brep.CreateFromCornerPoints(A, B, M, 0.001),
            rg.Brep.CreateFromCornerPoints(B, C, M, 0.001),
            rg.Brep.CreateFromCornerPoints(C, D, M, 0.001),
            rg.Brep.CreateFromCornerPoints(D, A, M, 0.001)
        ]

        side_area = sum(rg.AreaMassProperties.Compute(f).Area for f in faces)

        return base_area + side_area
    
    def Move(self, vector):
        if not isinstance(vector, rg.Vector3d):
            raise TypeError("Move expects a Rhino.Geometry.Vector3d")

        self.BaseFrame.Origin += vector

    def Flip(self):
        # Duplicate the pyramid
        newPyramid = self.Duplicate()

        # Rotation: 180 degrees around the base frame X axis
        angle = math.radians(180)
        axis = newPyramid.BaseFrame.XAxis
        center = newPyramid.BaseFrame.Origin

        rotation = rg.Transform.Rotation(angle, axis, center)

        # Apply rotation to the base frame
        newPyramid.BaseFrame.Transform(rotation)

        return newPyramid

class Building(Pyramid):

    def __init__(self, baseFrame, width, length, height, floors, windowRatio):
        # Initialize base Pyramid
        super(Building, self).__init__(baseFrame, width, length, height)

        # New properties
        self.Floors = floors
        self.WindowRatio = windowRatio

    def GetFloorHeight(self):
        return self.Height / float(self.Floors)

    def GetWindowArea(self):
        # Assume windows only on the four side faces (not the base)
        totalSurface = self.GetSurfaceArea()
        baseArea = self.Width * self.Length
        facadeArea = totalSurface - baseArea

        return facadeArea * self.WindowRatio
        
myPyramid = Pyramid(rg.Plane.WorldXY, 2, 6, 4)

a = myPyramid.GetEdges()

#Task1
b = myPyramid.GetSurfaceArea()

#Task2
v = rg.Vector3d(10, 0, 5)
copy = myPyramid.Duplicate()   #Move the pyramid: 10 units in X, 0 units in Y, 5 units up in Z
copy.Move(v)
c = copy.GetEdges()
#e = myPyramid.GetEdges()


#Task3
d = myPyramid.Flip().GetEdges()


#Task4
myBuilding = Building(rg.Plane.WorldXY, width=4, length=8, height=12, floors=3, windowRatio=0.3)
# e: Height of each floor
e = myBuilding.GetFloorHeight()
# f: Total window area
f = myBuilding.GetWindowArea()
g = myBuilding.GetEdges()
