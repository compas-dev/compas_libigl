# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

### Changed

* Applied the `no changelog` policy label automatically to Dependabot pull requests.

### Removed


## [0.8.0] 2026-12-11

### Added

Add missing igl functions to enable compas_slicer to drop the `libigl` dependency entirely:

- `cotmatrix` module: `trimesh_cotmatrix`, `trimesh_cotmatrix_entries`
- `grad` module: `trimesh_grad` (gradient operator)
- `meshing` module: `trimesh_cut_mesh`, `trimesh_face_components`
- `simplify` module: `ramer_douglas_peucker` (polyline simplification)

### Changed

* Resolved COMPAS 3 from PyPI for development and distribution checks, and switched CI, documentation and release workflows to the published compas-actions v2 tag and the `main` branch.
* Added explicit source/ray input validation and native result shape checks across numerical wrapper families, with documented `RuntimeError` failures for malformed backend results.
* Added lowest/current NumPy and SciPy CI coverage and raised the Python 3.12 NumPy baseline to 1.26.
* Made documentation examples explicit blocking Ruff and Pyright inputs and migrated their coordinate access to the current high-level mesh API.
* Migrated tests and examples from triangulation strategy objects and in-place setup mutation to the accepted non-mutating `Mesh.triangulated()` conversion.
* Standardized migrated triangle-mesh operations on structural `(vertices, triangles)` buffers, including NumPy arrays, with shared native buffer normalization at the libigl boundary.
* Defined constant scalar fields as producing an empty isoline result instead of degenerate unused points.
* Kept curvature as a package-owned direct API because its conventions do not match the core COMPAS plugin contract.
* Aligned annotations and made Pyright a blocking continuous-integration check.
* Marked built distributions as PEP 561 typed packages and added installed-wheel consumer verification.
* Added reviewed stubs for all 13 native extension modules, completed annotations for every public wrapper and plugin implementation, and aligned structural inputs with `compas.typing`.
* Updated the runtime and wheel-test dependency baseline to COMPAS 3.
* Modernized dependency locking, documentation, native build provenance, continuous integration, and release workflows.
* Registered lightweight category plugin modules through the current `compas.plugins` entry-point discovery mechanism, kept native implementations lazily imported, added non-mutating planarization normalization and result-shape checks, and removed the obsolete `__all_plugins__` list.

### Removed

* Removed the requirement to construct `compas.geometry.Tessellation` objects before calling the migrated triangle-mesh operations.

## [0.7.6] 2025-09-04

### Added

### Changed

### Removed


## [0.7.5] 2025-09-03

### Added

### Changed

* Fixed `compas_libigl` plugins are not detected.
* Add project dependency groups in pyproject.toml.
* Change requirements.txt to pyproject.toml.

### Removed


## [0.7.4] 2025-06-26

### Added

* Add winding check in map_mesh function.

### Changed

* Added meshpatter unify_cycles from COMPAS, LIBIGL has only triangle BFS.

### Removed


## [0.7.3] 2025-06-25

### Added

### Changed

* Changed type binding to type casting.

### Removed


## [0.7.2] 2025-06-24

### Added

### Changed

* Removed C++ aliases to minimum.

### Removed

* Removed all the types_std imports from the code. Instead type casters are used: https://nanobind.readthedocs.io/en/latest/exchanging.html .


## [0.7.1] 2025-06-24

### Added

### Changed

* Changed location of `TESSAGON_TYPES` to `compas_libigl.mapping.TESSAGON_TYPES`.
* Changed nanobind types import, from individual types to a single module import.

### Removed


## [0.7.0] 2025-06-04

### Added

- Added simplified borders to map_mesh function.
- Added fixed points to map_mesh function.

### Changed

- Fixed point welding bug in map_mesh function.
- Changed example_isolines to work with the new compas_viewer.
- GA for cibuildwheel, bring back the tessagon test.
- Fixed planarize method to handle triangles.

### Removed


## [0.6.0] 2025-06-04

### Added

- Added map_pattern_to_mesh function.

### Changed

- Changed map_mesh pattern to output more detailed information about the mapping: vertices, faces, normals, boundaries, group indices.
- Changed examples and test to use new map_mesh function.

### Removed


## [0.5.0] 2025-04-18

### Added

* Added Clipper2 to CMakeLists.txt

### Changed

* Mapping method crops the pattern mesh to the boundaries of the target mesh.

### Removed

* Removed all the modules from __init__.py

## [0.4.0] 2025-04-05

### Added

* Add mesh_map using barycentric coordinates.
* Add tessagon for mesh_map example.

### Changed

### Removed

## [0.3.1] 2025-04-01

### Added

### Changed

* Pybind11 build system was updated to Nanobind.
* Github actions workflow was updated for pypi support.
* Documentation was updated to build without errors.

### Removed


## [0.3.1] 2023-12-05

### Added

### Changed

### Removed


## [0.3.0] 2023-12-05

### Added

### Changed

### Removed


## [0.2.5] 2023-12-05

### Added

### Changed

### Removed


## [0.2.4] 2023-12-05

### Added

### Changed

### Removed


## [0.2.3] 2023-11-23

### Added

### Changed

### Removed


## [0.2.2] 2023-11-22

### Added

### Changed

### Removed


## [0.2.1] 2023-11-22

### Added

### Changed

### Removed


## [0.2.0] 2023-11-22

### Added

### Changed

### Removed
