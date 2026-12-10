import numpy as np
from compas.linalg import add_vectors
from compas.linalg import scale_vector
from compas_libigl.intersections import intersection_ray_mesh
from compas_libigl.intersections import intersection_rays_mesh


def test_intersection_ray_mesh(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    centroid = tubemesh.centroid
    ray = [centroid[0], centroid[1], 0], [0, 0, 1.0]
    hits = intersection_ray_mesh(ray, triangle_mesh.to_vertices_and_faces())
    assert len(hits) == 1
    # Test computing intersection point
    point = add_vectors(ray[0], scale_vector(ray[1], hits[0][3]))
    assert len(point) == 3


def test_intersection_rays_mesh(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    x, y, _ = tubemesh.centroid
    top = max(tubemesh.vertices_attribute("z")) + 1.0
    rays = [([x, y, 0], [0, 0, 1.0]), ([x, y, top], [0, 0, -1.0])]
    hits = intersection_rays_mesh(rays=rays, M=M)
    assert [len(ray_hits) for ray_hits in hits] == [1, 1]


def test_intersection_rays_mesh_accepts_numpy_rays(tubemesh):
    triangle_mesh = tubemesh.triangulated()
    M = triangle_mesh.to_vertices_and_faces()
    x, y, _ = tubemesh.centroid
    top = max(tubemesh.vertices_attribute("z")) + 1.0
    rays = np.asarray(
        [
            [[x, y, 0.0], [0.0, 0.0, 1.0]],
            [[x, y, top], [0.0, 0.0, -1.0]],
        ],
        dtype=np.float64,
    )

    hits = intersection_rays_mesh(rays=rays, M=M)

    assert [len(ray_hits) for ray_hits in hits] == [1, 1]
