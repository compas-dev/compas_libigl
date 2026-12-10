from compas_libigl.grad import trimesh_grad


def test_trimesh_grad(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    G = trimesh_grad(M=M)
    # Gradient operator is (3*F) x V sparse matrix
    # When multiplied by V-length scalar field, produces 3F gradient components
    assert G.shape is not None
    assert G.shape[0] == 3 * len(M[1])
    assert G.shape[1] == tubemesh.number_of_vertices()
