from compas_libigl.curvature import trimesh_gaussian_curvature, trimesh_principal_curvature


def test_trimesh_gaussian_curvature(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    K = trimesh_gaussian_curvature(M=M)
    assert len(K) == tubemesh.number_of_vertices()


def test_trimesh_principal_curvature(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    PD1, PD2, PV1, PV2 = trimesh_principal_curvature(M=M)
    assert len(PV1) == tubemesh.number_of_vertices()
