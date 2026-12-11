from compas_libigl.cotmatrix import trimesh_cotmatrix, trimesh_cotmatrix_entries


def test_trimesh_cotmatrix(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    L = trimesh_cotmatrix(M=M)
    # Cotmatrix is V x V sparse matrix
    assert L.shape is not None
    assert L.shape[0] == tubemesh.number_of_vertices()
    assert L.shape[1] == tubemesh.number_of_vertices()


def test_trimesh_cotmatrix_entries(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    C = trimesh_cotmatrix_entries(M=M)
    # Cotmatrix entries is F x 3 (one cotan per edge per face)
    assert C.shape[0] == len(M[1])
    assert C.shape[1] == 3
