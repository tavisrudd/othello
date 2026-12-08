import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
G=nx.Graph();G.add_edges_from((i,(i+1)%10) for i in range(10));G.add_edges_from((i,i+10) for i in range(10));G.add_edges_from((i+10,(i+2)%10+10) for i in range(10))
outer=[10,12,14,16,18]; theta=np.pi/2+2*np.pi*np.arange(5)/5; pos={i:np.array([np.cos(t),np.sin(t)]) for i,t in zip(outer,theta)}
inner=sorted(set(G)-set(outer));A=np.zeros((len(inner),len(inner)));B=np.zeros((len(inner),2))
for k,i in enumerate(inner):
 A[k,k]=G.degree(i)
 for j in G[i]:
  if j in pos:B[k]+=pos[j]
  else:A[k,inner.index(j)]-=1
pos.update(dict(zip(inner,np.linalg.solve(A,B))))
fig,ax=plt.subplots(figsize=(5.1,4.5));nx.draw_networkx_edges(G,pos,ax=ax,width=1.4,edge_color='#50677a');nx.draw_networkx_nodes(G,pos,ax=ax,node_color='#156b70',node_size=210,linewidths=.9,edgecolors='white');nx.draw_networkx_labels(G,pos,ax=ax,font_size=8,font_color='white');ax.set_aspect('equal');ax.axis('off');fig.savefig('dodecahedron.pdf',bbox_inches='tight',pad_inches=.08);plt.close(fig)
