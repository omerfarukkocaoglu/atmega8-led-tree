import sys,pathlib,json
import numpy as np
import trimesh
from OCP.STEPControl import STEPControl_Reader
from OCP.IFSelect import IFSelect_RetDone
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepMesh import BRepMesh_IncrementalMesh
from OCP.StlAPI import StlAPI_Writer
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE,TopAbs_REVERSED,TopAbs_SOLID
from OCP.TopoDS import TopoDS
from OCP.TopLoc import TopLoc_Location
from OCP.BRep import BRep_Tool
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
repo=pathlib.Path(__file__).resolve().parents[1]
(repo/'mechanical/stl').mkdir(parents=True,exist_ok=True)
(repo/'mechanical/previews').mkdir(parents=True,exist_ok=True)
result=[]
for name in ['enclosure-body','bottom-cover']:
 reader=STEPControl_Reader()
 assert reader.ReadFile(str(repo/'mechanical/step'/f'{name}.step'))==IFSelect_RetDone
 reader.TransferRoots();shape=reader.OneShape()
 box=Bnd_Box();BRepBndLib.AddOptimal_s(shape,box,False,False)
 pmin=box.CornerMin();pmax=box.CornerMax();bounds=[pmin.X(),pmin.Y(),pmin.Z(),pmax.X(),pmax.Y(),pmax.Z()];size=[bounds[i+3]-bounds[i] for i in range(3)]
 valid=BRepCheck_Analyzer(shape).IsValid()
 solids=0;ex=TopExp_Explorer(shape,TopAbs_SOLID)
 while ex.More():solids+=1;ex.Next()
 BRepMesh_IncrementalMesh(shape,0.08,False,0.25,True).Perform()
 writer=StlAPI_Writer();writer.ASCIIMode=False
 assert writer.Write(shape,str(repo/'mechanical/stl'/f'{name}.stl'))
 clean=trimesh.load(repo/'mechanical/stl'/f'{name}.stl',force='mesh')
 raw_triangles=len(clean.faces);clean.update_faces(clean.nondegenerate_faces());clean.remove_unreferenced_vertices()
 removed_degenerate=raw_triangles-len(clean.faces)
 assert clean.is_watertight
 clean.export(repo/'mechanical/stl'/f'{name}.stl')
 assert trimesh.load(repo/'mechanical/stl'/f'{name}.stl',force='mesh').is_watertight
 triangles=[];ex=TopExp_Explorer(shape,TopAbs_FACE)
 while ex.More():
  face=TopoDS.Face(ex.Current());loc=TopLoc_Location();mesh=BRep_Tool.Triangulation_s(face,loc)
  if mesh:
   tr=loc.Transformation()
   for i in range(1,mesh.NbTriangles()+1):
    ids=mesh.Triangle(i).Get()
    if face.Orientation()==TopAbs_REVERSED:ids=ids[::-1]
    xyz=[mesh.Node(k).Transformed(tr) for k in ids]
    triangles.append([[p.X(),p.Y(),p.Z()] for p in xyz])
  ex.Next()
 a=np.array(triangles)
 for view,el,az in [('outside',25,-65),('inside',-35,-65)]:
  fig=plt.figure(figsize=(8,7),facecolor='#f7f7f4');ax=fig.add_subplot(111,projection='3d')
  ax.set_facecolor('#f7f7f4')
  norm=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);length=np.linalg.norm(norm,axis=1);norm=norm/np.maximum(length[:,None],1e-12);light=np.array([-.4,-.5,.77]);light/=np.linalg.norm(light);shade=.5+.45*np.abs(norm@light);base=np.array(matplotlib.colors.to_rgb('#b97948'));facecolors=shade[:,None]*base[None,:];col=Poly3DCollection(a,facecolors=facecolors,edgecolors='none',linewidths=0,antialiased=False)
  ax.add_collection3d(col)
  lo=a.reshape(-1,3).min(0);hi=a.reshape(-1,3).max(0);center=(lo+hi)/2;span=(hi-lo).max()/2*1.08
  ax.set_xlim(center[0]-span,center[0]+span);ax.set_ylim(center[1]-span,center[1]+span);ax.set_zlim(center[2]-span*.65,center[2]+span*.65)
  ax.set_box_aspect((1,1,.65));ax.view_init(elev=el,azim=az);ax.set_axis_off()
  ax.set_title(f'{name.replace("-"," ").title()} | STEP-derived preview',fontsize=14,pad=0)
  fig.text(.5,.05,'CAD rendering — not a photograph. Geometry unchanged.',ha='center',fontsize=10,color='#555')
  fig.savefig(repo/'mechanical/previews'/f'{name}-{view}.png',dpi=160,bbox_inches='tight');plt.close(fig)
 result.append(dict(part=name,bounds_mm=bounds,size_mm=size,valid_brep=valid,solids=solids,source_triangles=len(a),triangles=len(clean.faces),removed_numerical_degenerate_faces=removed_degenerate,stl_watertight=True,stl_linear_deflection_mm=.08,stl_angular_deflection_rad=.25))
(repo/'mechanical/inspection.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
