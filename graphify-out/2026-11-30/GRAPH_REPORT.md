# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 108 files · ~233,259 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 248 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2902 nodes · 6241 edges · 166 communities (72 shown, 94 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 273 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b1e505ef`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_horses3d_hsol.py
- Horses3DReader
- gandalf/generate_docs.py
- numpy.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- frodo.py
- ARAGORN
- FilenamePattern
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- topology.py
- pytest
- CodaLog
- test_legolas_convert.py
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- test_legolas_solution.py
- Mesh
- Quality
- viewer.py
- test_horses2plt.py
- LEGOLAS
- gci_running
- .extract_inputs
- Weapons
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- os
- BaseReader
- Horses3DRing
- Resolution
- CaseRef
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- test_legolas_locate.py
- ndarray
- CODASingleReader
- MonitorHandle
- legolas/generate_docs.py
- PYLOMReader
- ClusterPlotter
- gimli.py
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- legolas/__init__.py
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- .create_final_tensor
- CODASingleStats
- _select_model_worker
- ordering.py
- pattern_pocket_ant
- viewer.py
- FotR/__init__.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- Census
- _Shortcut
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- rings/horses3d.py
- CODAReader
- re
- .surface_derivative
- test_legolas_resolution.py
- make_solver_repo
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- _install_stub_modules
- Viewer
- GmshCase
- test_coda_monitor.py
- ._normalise_cases_idx
- read_control_bcs
- marino2024_casos.py
- main
- .fit
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- CellBlock
- test_horses3d.py
- _centroids_from_conec
- _make_mesh
- .extract_inputs
- BaseResiduals
- BaseStats
- .eval_formula
- _FakeDB
- _StubReader
- test_fsp_report_and_load_campaign
- test_sam_greengauss.py
- _collect
- .load
- ._static
- ._parse_control_file
- write_stats_file
- flow_horses3d.py
- flow_numpy.py
- ._infer_geometric_g
- is_finished
- _make_basic_dataset
- _FakeReader
- hmesh.py

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 78 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 35 edges
8. `SAM` - 31 edges
9. `_generate()` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `state()` --calls--> `FRODO`  [INFERRED]
  examples/horses3d/marino2024_casos.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_pylom.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (166 total, 94 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.11
Nodes (26): read_solution(), to_nodes(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_find_solutions(), test_gradient_count_deduced_when_not_five() (+18 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "numpy.py"
Cohesion: 0.05
Nodes (28): gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code() (+20 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (20): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+12 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "frodo.py"
Cohesion: 0.06
Nodes (6): SAM, BaseSets, NUMPYFILESets, PYLOMSets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.13
Nodes (11): all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys(), face_rows(), group_keys() (+3 more)

### Community 14 - "pytest"
Cohesion: 0.08
Nodes (24): test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises() (+16 more)

### Community 16 - "test_legolas_convert.py"
Cohesion: 0.26
Nodes (11): curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_vtk_tables_match_vtk(), test_vtm_has_the_volume_and_one_block_per_boundary(), test_vtu_lagrange_is_read_back_by_vtk() (+3 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.11
Nodes (23): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+15 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (34): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+26 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.08
Nodes (35): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+27 more)

### Community 23 - "Mesh"
Cohesion: 0.09
Nodes (14): Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary(), section_faces() (+6 more)

### Community 25 - "viewer.py"
Cohesion: 0.10
Nodes (7): _label_better(), launch(), _normalise_fields(), _normalise_node_fields(), _save_fields(), Viewer, test_launch_reports_a_failing_server()

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.12
Nodes (24): LEGOLAS, Boundary, box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case(), test_check_bcs_finds_each_problem() (+16 more)

### Community 28 - "gci_running"
Cohesion: 0.16
Nodes (8): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_case(), _write_monitor(), _write_stage()

### Community 29 - ".extract_inputs"
Cohesion: 0.12
Nodes (9): log(), run(), log(), run(), juntar_db(), read_db_CODA(), read_db(), db() (+1 more)

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.07
Nodes (17): _field(), find_solutions(), HorsesHeader, HorsesLayout, IncompleteFileError, _layout_from_size(), read_header(), read_mesh() (+9 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (21): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_is_atomic_per_case(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls() (+13 more)

### Community 36 - "os"
Cohesion: 0.05
Nodes (7): symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), __getattr__()

### Community 38 - "Horses3DRing"
Cohesion: 0.10
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 44 - "earendils_light.py"
Cohesion: 0.16
Nodes (7): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.19
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.13
Nodes (32): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+24 more)

### Community 49 - "test_legolas_locate.py"
Cohesion: 0.18
Nodes (8): lagrange(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra(), test_turbine_actuator_stations(), test_lagrange_reproduces_polynomials_and_derivatives()

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "cgns.py"
Cohesion: 0.10
Nodes (17): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+9 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "legolas/__init__.py"
Cohesion: 0.10
Nodes (10): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths() (+2 more)

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 72 - "ordering.py"
Cohesion: 0.16
Nodes (9): _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), _trilinear_inverse() (+1 more)

### Community 74 - "viewer.py"
Cohesion: 0.11
Nodes (11): thrust_model_A(), build(), build_cells(), code(), execute_notebook(), export_html(), main(), md() (+3 more)

### Community 75 - "FotR/__init__.py"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "CODASets"
Cohesion: 0.11
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.10
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 89 - "re"
Cohesion: 0.10
Nodes (13): _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs(), _slurm_node_cpus() (+5 more)

### Community 91 - "test_legolas_resolution.py"
Cohesion: 0.18
Nodes (12): first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box(), test_sphere_first_node() (+4 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 96 - "Locate"
Cohesion: 0.16
Nodes (5): Locate, _newton_hex(), _newton_trilinear(), read_actuator_points(), test_read_actuator_points()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 107 - "read_control_bcs"
Cohesion: 0.21
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 108 - "marino2024_casos.py"
Cohesion: 0.33
Nodes (6): case_dir(), generate(), root(), state(), submit(), reader()

### Community 109 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "CellBlock"
Cohesion: 0.11
Nodes (5): _decode(), read(), CellBlock, test_linear_kinds_are_oriented_for_vtk(), test_inverted_cell_is_negative_and_an_error()

### Community 117 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 120 - "_make_mesh"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 123 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 129 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 133 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 139 - "test_sam_greengauss.py"
Cohesion: 0.38
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 143 - ".load"
Cohesion: 0.25
Nodes (4): _stats_variables(), primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible()

### Community 149 - "write_stats_file"
Cohesion: 0.50
Nodes (4): _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **94 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `frodo.py` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `BaseReader`, `.create_final_tensor`, `Backpack`, `CODAResiduals`, `CODASingleSets`, `re`, `HDF5reader`, `Weapons`?**
  _High betweenness centrality (0.130) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11341463414634147 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `frodo.py`, `pattern_pocket_ant`, `.GMM`, `HorsesLazyField`, `pattern_pocket`, `.eval_formula`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `re`, `EarendilsLight`, `numpy.py`, `os`, `test_merge_datasets.py`, `frodo.py`, `.summary_data`, `marino2024_casos.py`, `gci_running`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `.__getattr__`, `BaseStats`, `flow_horses3d.py`, `flow_numpy.py`, `_centroids_from_conec`, `.__init__`, `BaseResiduals`, `.extract_inputs`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._