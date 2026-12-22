from pathlib import Path
import vtk
from PIL import Image,ImageDraw,ImageFont
out=Path(__file__).resolve().parent
r=vtk.vtkRenderer()
r.SetBackground(.96,.97,.98)
w=vtk.vtkRenderWindow()
w.SetOffScreenRendering(1)
w.AddRenderer(r)
w.SetSize(1500,1500)
for name,angle,position,color in [
 ('00-Chassis',0,(0,0,0),(.22,.38,.53)),
 ('01-Hood',180,(0,214,110+120),(.57,.71,.81)),
 ('02-Back-plate',-90,(3.3,211,106.7+56),(.98,.58,.18))]:
    reader=vtk.vtkSTLReader()
    reader.SetFileName(str(out/(name+'.stl')))
    mapper=vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(reader.GetOutputPort())
    actor=vtk.vtkActor()
    actor.SetMapper(mapper)
    actor.RotateX(angle)
    actor.SetPosition(*position)
    actor.GetProperty().SetColor(*color)
    actor.GetProperty().SetAmbient(.29)
    actor.GetProperty().SetDiffuse(.74)
    r.AddActor(actor)
cam=r.GetActiveCamera()
cam.SetPosition(410,750,395)
cam.SetFocalPoint(107,107,115)
cam.SetViewUp(0,0,1)
cam.ParallelProjectionOn()
cam.SetParallelScale(180)
r.ResetCameraClippingRange()
w.Render()
f=vtk.vtkWindowToImageFilter()
f.SetInput(w)
f.Update()
writer=vtk.vtkPNGWriter()
writer.SetFileName(str(out/'Exploded.png'))
writer.SetInputConnection(f.GetOutputPort())
writer.Write()
w.Finalize()
