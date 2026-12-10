from compas_libigl.massmatrix import trimesh_massmatrix


def test_trimesh_massmatrix(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    mass = trimesh_massmatrix(triangle_mesh.to_vertices_and_faces())
    assert len(mass) == tubemesh.number_of_vertices()
