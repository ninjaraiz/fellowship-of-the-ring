# Graph Report - fellowship-of-the-ring  (2026-11-24)

## Corpus Check
- 115 files · ~225,922 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 57 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 57 of 186 files seen (31%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2845 nodes · 6171 edges · 144 communities (71 shown, 73 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 271 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `81da02a0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_horses3d_hsol.py
- Horses3DReader
- gandalf/generate_docs.py
- test_coda_single_sets.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- SAM
- ARAGORN
- FilenamePattern
- CODAStats
- CODASets
- test_numpy_reader.py
- Census
- test_coda_subsets.py
- CodaLog
- Resolution
- test_coda_monitor.py
- test_legolas_solution.py
- test_legolas_io.py
- Convert
- CODASingleSets
- viewer.py
- NUMPYFILEReader
- LEGOLAS
- GIMLI
- test_horses2plt.py
- census.py
- gci_running
- test_rings_gandalf.py
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- .extract_inputs
- XFoilCase
- ViewerServer
- topology.py
- Mesh
- Horses3DRing
- quality.py
- CaseRef
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- numpy.py
- ndarray
- MonitorHandle
- legolas/generate_docs.py
- NUMPYFILEReader
- ClusterPlotter
- gimli.py
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- os
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- test_legolas_locate.py
- hex_face_grid
- .create_final_tensor
- Quality
- _select_model_worker
- BaseStats
- pattern_pocket_ant
- build_gci_report.py
- .restart_stalled_cases
- coda_log.py
- server
- frodo_sam/generate_docs.py
- CODASingleStats
- _Shortcut
- HorsesLazyField
- _LazyModule
- _FakeDB
- test_earendils_light.py
- scene.py
- rings/horses3d.py
- CODAReader
- residuals/coda.py
- .surface_derivative
- read_header
- ._normalise_cases_idx
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- _install_stub_modules
- ViewerHandle
- GmshCase
- test_coda_monitor.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- .fit
- read_stats
- flow_coda.py
- _fake_sbatch
- _dedent
- pytest
- pattern_pocket
- _registry_entries
- box_mesh
- make_solver_repo
- _restart_script_text
- FRODO
- to_nodes
- os
- flow_horses3d.py
- flow_numpy.py
- merge_points
- gci_root
- .eval_formula
- flow_pylom.py
- section_faces
- primitive_variables
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- reader
- _collect
- test_unfinished_case_is_extracted_from_the_stages_it_has
- test_sets_imports_without_pylom
- .add_aux

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 106 edges
2. `FRODO` - 73 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 54 edges
6. `CellBlock` - 45 edges
7. `CODAResiduals` - 36 edges
8. `SAM` - 36 edges
9. `CODASets` - 30 edges
10. `_make_reader()` - 30 edges

## Surprising Connections (you probably didn't know these)
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_pylom.py → FotR/characters/frodo.py
- `read_db_CODA()` --calls--> `FRODO`  [EXTRACTED]
  examples/dataset_TIFON_merge.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (144 total, 73 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.14
Nodes (19): find_solutions(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_find_solutions(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor() (+11 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.05
Nodes (23): test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_drops_variables_missing_in_some_case() (+15 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.10
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "SAM"
Cohesion: 0.08
Nodes (4): BaseReader, SAM, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "CODASets"
Cohesion: 0.09
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (12): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+4 more)

### Community 18 - "test_legolas_solution.py"
Cohesion: 0.15
Nodes (17): solution_nodes(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_series_lists_complete_autosaves_of_one_order(), test_show_reads_the_solution_in_the_server_process() (+9 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (34): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+26 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "viewer.py"
Cohesion: 0.08
Nodes (7): _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info(), Viewer

### Community 24 - "LEGOLAS"
Cohesion: 0.16
Nodes (20): LEGOLAS, box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case(), test_check_bcs_finds_each_problem(), test_check_bcs_type_100_on_the_skin_and_missing_ini() (+12 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.04
Nodes (26): BaseSets, Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes() (+18 more)

### Community 27 - "census.py"
Cohesion: 0.21
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), _vec(), test_read_control_bcs(), test_read_ini_bcs()

### Community 28 - "gci_running"
Cohesion: 0.13
Nodes (12): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_parse_joins_by_folder_and_records_mesh(), test_residuals_reuse_coda_class() (+4 more)

### Community 29 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (26): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+18 more)

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.13
Nodes (11): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches() (+3 more)

### Community 33 - ".extract_inputs"
Cohesion: 0.13
Nodes (14): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases() (+6 more)

### Community 35 - "ViewerServer"
Cohesion: 0.07
Nodes (3): pack(), _Handler, ViewerServer

### Community 36 - "topology.py"
Cohesion: 0.15
Nodes (10): all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys(), group_keys(), match_faces() (+2 more)

### Community 37 - "Mesh"
Cohesion: 0.08
Nodes (11): read(), _decode(), read(), Boundary, CellBlock, Mesh, test_compare_renumbered_and_other_order(), test_points_in_tetrahedra() (+3 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (5): Horses3DRing, test_fsp_report_and_load_campaign(), test_submit_cases_in_a_new_session(), _uniform(), _write_hsol()

### Community 39 - "quality.py"
Cohesion: 0.09
Nodes (11): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths() (+3 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.13
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.18
Nodes (28): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped() (+20 more)

### Community 49 - "numpy.py"
Cohesion: 0.10
Nodes (29): first_node_fraction(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_lagrange_reproduces_polynomials_and_derivatives() (+21 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "cgns.py"
Cohesion: 0.08
Nodes (19): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+11 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "os"
Cohesion: 0.06
Nodes (5): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 67 - "test_legolas_locate.py"
Cohesion: 0.23
Nodes (7): read_actuator_points(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_read_actuator_points(), test_turbine_actuator_stations()

### Community 68 - "hex_face_grid"
Cohesion: 0.12
Nodes (7): _corner_ijk(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), test_face_grids_point_outward()

### Community 74 - "build_gci_report.py"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 75 - ".restart_stalled_cases"
Cohesion: 0.12
Nodes (7): _output_stage(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 76 - "coda_log.py"
Cohesion: 0.15
Nodes (4): find_logs(), _finite(), _parse_date(), test_find_logs_sorts_by_job_id()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "scene.py"
Cohesion: 0.13
Nodes (7): cell_info(), _hex_edges(), _row_boundary(), _tris_per_face(), zone_faces(), zone_list(), face_rows()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 89 - "residuals/coda.py"
Cohesion: 0.12
Nodes (6): launch(), _current_slurm_cluster(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus(), launch()

### Community 91 - "read_header"
Cohesion: 0.18
Nodes (5): HorsesHeader, read_header(), test_header_fields(), test_incomplete_file(), test_not_a_horses_file()

### Community 92 - "._normalise_cases_idx"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 96 - "Locate"
Cohesion: 0.17
Nodes (4): Locate, _newton_hex(), _newton_trilinear(), lagrange()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (24): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_case_selection_errors() (+16 more)

### Community 105 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 108 - "read_stats"
Cohesion: 0.28
Nodes (6): read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "pytest"
Cohesion: 0.20
Nodes (15): test_primitive_variables_free_stream(), test_read_control_bcs_unclosed(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk() (+7 more)

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "box_mesh"
Cohesion: 0.13
Nodes (19): face_geometry(), origin(), box_mesh(), test_sample_needs_a_solution(), _get(), server(), test_big_zones_start_hidden(), test_cell_info_neighbours_and_boundaries() (+11 more)

### Community 116 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_mesh(), make_solver_repo(), repo(), src()

### Community 117 - "_restart_script_text"
Cohesion: 0.33
Nodes (4): _patch_line(), _restart_script_text(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name()

### Community 118 - "FRODO"
Cohesion: 0.12
Nodes (3): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_mesh_map_is_loaded_and_used()

### Community 119 - "to_nodes"
Cohesion: 0.23
Nodes (6): read_solution(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only(), test_real_sphere(), test_to_nodes_local_order()

### Community 120 - "os"
Cohesion: 0.07
Nodes (4): main(), symlog(), _load(), __getattr__()

### Community 125 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

## Knowledge Gaps
- **73 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `Horses3DReader`, `CODASets`, `CODASingleSets`, `.add_aux`, `test_horses2plt.py`, `Weapons`, `PYLOMSets`, `Backpack`, `CODAResiduals`, `NUMPYFILEReader`, `HDF5reader`, `os`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `CODAReader`, `residuals/coda.py`, `EarendilsLight`, `FRODO`, `os`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13793103448275862 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `SAM`, `pattern_pocket_ant`, `.GMM`, `HorsesLazyField`, `pattern_pocket`, `.eval_formula`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `CODAResiduals` connect `CODAResiduals` to `LazyRegistry`, `test_coda_restart.py`, `MonitorServer`, `SAM`, `test_coda_monitor.py`, `Horses3DResiduals`, `.restart_stalled_cases`, `server`, `.__init__`, `residuals/coda.py`, `.get_df_residuals_from_txt`, `gci_running`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._