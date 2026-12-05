# Periodic lonsdaleite graph supplied by pinned implementation

Vertices (c,b) in Z^d times {0,1,2,3}, start (0,0); write u=sum(e_j,j=0..d-2), v=e_(d-1). Basis0 has neighbor (c,2), and (c+u-e_j,1) for j<d-1 plus (c+u,1); basis1 has (c,3), (c-u+e_j,0), (c-u,0). Basis2 has (c,0), (c+u+v-e_j,3), (c+u+v,3); basis3 has (c,1), (c-u-v+e_j,2), (c-u-v,2). Shells count new distinct vertices at shortest distance, not walks. This is the precise pinned implementation; its equivalence to the crystallographic construction is not independently audited.

Dimensions4,5,6 correspond to A008524,A008525,A008526. Actual origin and inserted first-neighbor terms checked. Published graph correspondence and all-index shell/continuation theorem remain deferred. A finite basis does not turn shortest-distance shells into adjacency-power counts.
