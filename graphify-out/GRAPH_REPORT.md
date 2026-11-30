# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 109 files · ~234,067 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 249 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2920 nodes · 6285 edges · 171 communities (74 shown, 97 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 276 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5c358be5`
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
- os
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
- CaseRef
- test_legolas_solution.py
- Mesh
- Quality
- viewer.py
- test_horses2plt.py
- LEGOLAS
- BaseRing
- .extract_inputs
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- test_coda_single.py
- XFoilCase
- ViewerServer
- FotR/__init__.py
- BaseReader
- Horses3DRing
- Resolution
- read_solution
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- pytest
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
- cell_info
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- .get_all_final_residuals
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
- test_coda_residuals_consistency.py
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
- rings/coda.py
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- read
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- BaseSets
- read_control_bcs
- .worst
- main
- .fit
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- find_solutions
- .__init__
- test_horses3d.py
- _centroids_from_conec
- _make_mesh
- FRODO
- .extract_inputs
- gci_root
- BaseStats
- .eval_formula
- earendils_light.py
- .report
- test_fsp_report_and_load_campaign
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- test_sets_imports_without_pylom
- _collect
- .load
- test_case_ref_rereads_when_nothing_is_materialised
- ._parse_control_file
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- flow_horses3d.py
- test_save_to_npy_round_trips_through_the_numpy_reader
- ._infer_geometric_g
- is_finished
- _make_basic_dataset
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- _FakeReader
- test_richardson_all_mode_finds_wider_refinement_ratios
- merge_points

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 78 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 36 edges
8. `_generate()` - 31 edges
9. `_ring()` - 31 edges
10. `SAM` - 30 edges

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

## Communities (171 total, 97 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (18): element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces(), test_import_needs_numpy_only() (+10 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.09
Nodes (15): test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_normalises_over_the_whole_tensor(), test_reduce_cases_accepts_a_callable(), test_reduce_cases_builds_one_row_per_case() (+7 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (20): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+12 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.11
Nodes (3): SAM, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.16
Nodes (10): all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys(), group_keys(), match_faces() (+2 more)

### Community 14 - "pytest"
Cohesion: 0.05
Nodes (13): _install_stub_modules(), reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises() (+5 more)

### Community 16 - "test_legolas_convert.py"
Cohesion: 0.13
Nodes (15): _decode(), read(), CellBlock, curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube() (+7 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+13 more)

### Community 19 - "numpy.py"
Cohesion: 0.09
Nodes (28): tensor_monotonic(), read_control_keys(), _bc(), _cgns_node(), _cgns_str(), _face_rows(), _grid(), _inverse() (+20 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.15
Nodes (17): solution_nodes(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_series_lists_complete_autosaves_of_one_order(), test_show_reads_the_solution_in_the_server_process() (+9 more)

### Community 23 - "Mesh"
Cohesion: 0.09
Nodes (11): read(), Mesh, _corner_range(), face_geometry(), origin(), section_faces(), _tris_per_face(), test_decimation_respects_the_budget() (+3 more)

### Community 25 - "viewer.py"
Cohesion: 0.11
Nodes (6): _label_better(), launch(), _normalise_fields(), _normalise_node_fields(), _save_fields(), Viewer

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.10
Nodes (29): LEGOLAS, Boundary, box_mesh(), box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case() (+21 more)

### Community 28 - "BaseRing"
Cohesion: 0.10
Nodes (3): BaseRing, test_expand_nodelist(), test_job_name_pairs_and_fallback()

### Community 29 - ".extract_inputs"
Cohesion: 0.11
Nodes (10): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+2 more)

### Community 30 - "Weapons"
Cohesion: 0.09
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.14
Nodes (7): HorsesLayout, IncompleteFileError, _layout_from_size(), _record_bytes(), _sample_matches(), scan(), _walk()

### Community 33 - "test_coda_single.py"
Cohesion: 0.08
Nodes (20): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+12 more)

### Community 36 - "FotR/__init__.py"
Cohesion: 0.09
Nodes (8): case_dir(), generate(), root(), state(), submit(), symlog(), __getattr__(), __getattr__()

### Community 38 - "Horses3DRing"
Cohesion: 0.10
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "read_solution"
Cohesion: 0.17
Nodes (11): _field(), read_mesh(), _read_records(), read_solution(), _selection(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only() (+3 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.18
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.13
Nodes (32): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+24 more)

### Community 49 - "pytest"
Cohesion: 0.09
Nodes (29): test_primitive_variables_free_stream(), test_read_control_bcs_unclosed(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_lagrange_reproduces_polynomials_and_derivatives() (+21 more)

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
Cohesion: 0.07
Nodes (19): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+11 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.07
Nodes (27): _FakeDB, _install_stub_modules(), _load_codasets(), _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises() (+19 more)

### Community 62 - "legolas/__init__.py"
Cohesion: 0.06
Nodes (20): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+12 more)

### Community 63 - "cell_info"
Cohesion: 0.15
Nodes (5): cell_info(), _row_boundary(), zone_faces(), zone_list(), face_rows()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 72 - "ordering.py"
Cohesion: 0.12
Nodes (8): _corner_ijk(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), _hex_edges(), test_face_grids_point_outward()

### Community 74 - "viewer.py"
Cohesion: 0.10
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

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.18
Nodes (9): _case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+1 more)

### Community 84 - "CODASets"
Cohesion: 0.07
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.10
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 89 - "re"
Cohesion: 0.11
Nodes (13): _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs(), _slurm_node_cpus() (+5 more)

### Community 91 - "test_legolas_resolution.py"
Cohesion: 0.14
Nodes (17): first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box() (+9 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 93 - "rings/coda.py"
Cohesion: 0.17
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 100 - "read"
Cohesion: 0.23
Nodes (5): _check_order(), detect_format(), _hdf5_flavour(), read(), test_detect_format_errors()

### Community 102 - "read_header"
Cohesion: 0.20
Nodes (4): HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 107 - "read_control_bcs"
Cohesion: 0.21
Nodes (5): read_control_bcs(), read_ini_bcs(), _strip(), test_read_control_bcs(), test_read_ini_bcs()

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

### Community 117 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 120 - "_make_mesh"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 121 - "FRODO"
Cohesion: 0.08
Nodes (8): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used(), test_numpy_reader_reads_the_old_save_to_npy_layout(), test_subsets_over_mesh_cases()

### Community 123 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 124 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 133 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 143 - ".load"
Cohesion: 0.20
Nodes (7): primitive_variables(), read_stats(), _stats_arrays(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `FotR/__init__.py`, `BaseReader`, `.create_final_tensor`, `Backpack`, `BaseSets`, `HDF5reader`, `CaseRef`, `re`, `BaseRing`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.123) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1477832512315271 - nodes in this community are weakly interconnected._
- **Why does `BaseRing` connect `BaseRing` to `EarendilsLight`, `.define_cases`, `FotR/__init__.py`, `Horses3DRing`, `os`, `Backpack`, `test_rings_gandalf.py`, `rings/horses3d.py`, `rings/coda.py`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `LazyRegistry`, `EarendilsLight`, `test_coda_single.py`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `FotR/__init__.py`, `os`, `test_extract_inputs_is_atomic_per_case`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `BaseStats`, `flow_horses3d.py`, `test_save_to_npy_round_trips_through_the_numpy_reader`, `_centroids_from_conec`, `re`, `.extract_inputs`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._