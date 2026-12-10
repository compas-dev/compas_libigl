from compas_libigl.boundaries import trimesh_boundaries


def test_trimesh_boundaries(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    boundaries = trimesh_boundaries(M=M)
    assert len(boundaries) == 1
