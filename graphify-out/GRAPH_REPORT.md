# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 109 files · ~234,542 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 249 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2927 nodes · 6292 edges · 173 communities (74 shown, 99 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 276 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `f810419f`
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
- box_mesh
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
- test_legolas_census.py
- CaseRef
- .extract_inputs
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- os
- BaseReader
- Horses3DRing
- Resolution
- to_nodes
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- test_legolas_quality.py
- ndarray
- coda_monitor.py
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
- quality.py
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- .create_final_tensor
- CODASingleStats
- _select_model_worker
- pattern_pocket_ant
- build_gci_report.py
- FotR/__init__.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- legolas/__init__.py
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
- LEGOLAS
- make_solver_repo
- .to_tecplot
- solver_tools/__init__.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- _FakeDB
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- types
- ._prepare_restart
- .fit
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- find_solutions
- NUMPYFILEReader
- _install_stub_modules
- _centroids_from_conec
- Horses3DSets
- marino2024_casos.py
- gci_root
- flow_coda.py
- .eval_formula
- select_files
- ._monitor_folders
- test_fsp_report_and_load_campaign
- ._launch
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- test_sets_imports_without_pylom
- _collect
- write_stats_file
- test_case_ref_rereads_when_nothing_is_materialised
- BaseResiduals
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_save_to_npy_round_trips_through_the_numpy_reader
- control_text
- mesh_for
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- stage
- test_richardson_all_mode_finds_wider_refinement_ratios

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 80 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 36 edges
8. `_generate()` - 31 edges
9. `_ring()` - 31 edges
10. `CODASets` - 30 edges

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

## Communities (173 total, 99 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.14
Nodes (21): read_solution(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+13 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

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
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.08
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "box_mesh"
Cohesion: 0.11
Nodes (22): launch(), box_mesh(), test_vtm_has_the_volume_and_one_block_per_boundary(), test_sample_needs_a_solution(), _get(), server(), test_an_internal_error_is_a_500_and_the_server_goes_on(), test_better_is_checked_in_both_kinds_of_field() (+14 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (14): reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+6 more)

### Community 16 - "test_legolas_convert.py"
Cohesion: 0.09
Nodes (19): _decode(), read(), Boundary, CellBlock, test_compare_renumbered_and_other_order(), test_duplicates_crack_and_collapsed(), test_watertight_flags_cells_touching_along_an_edge(), curved_box() (+11 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.11
Nodes (23): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+15 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (33): _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), _trilinear_inverse() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.11
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.17
Nodes (16): solution_nodes(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_series_lists_complete_autosaves_of_one_order(), test_show_reads_the_solution_in_the_server_process() (+8 more)

### Community 23 - "Mesh"
Cohesion: 0.05
Nodes (25): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), origin(), _row_boundary() (+17 more)

### Community 25 - "viewer.py"
Cohesion: 0.08
Nodes (8): _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info(), Viewer

### Community 26 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 27 - "test_legolas_census.py"
Cohesion: 0.12
Nodes (22): read_control_bcs(), read_ini_bcs(), _strip(), box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case() (+14 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.12
Nodes (10): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+2 more)

### Community 30 - "Weapons"
Cohesion: 0.09
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (12): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), read_stats(), _record_bytes() (+4 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (22): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls() (+14 more)

### Community 36 - "os"
Cohesion: 0.05
Nodes (11): symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _defined_zones(), _referenced_zones(), _strip_comment() (+3 more)

### Community 37 - "BaseReader"
Cohesion: 0.09
Nodes (6): BaseReader, db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall()

### Community 38 - "Horses3DRing"
Cohesion: 0.11
Nodes (5): Horses3DRing, is_finished(), test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "to_nodes"
Cohesion: 0.20
Nodes (7): primitive_variables(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.16
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.14
Nodes (30): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+22 more)

### Community 49 - "test_legolas_quality.py"
Cohesion: 0.14
Nodes (15): mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_inverted_cell_is_negative_and_an_error(), test_left_handed_blocks_are_turned_round() (+7 more)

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
Cohesion: 0.08
Nodes (17): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+9 more)

### Community 58 - "Solution"
Cohesion: 0.10
Nodes (3): _finite_range(), Solution, _stats_variables()

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "quality.py"
Cohesion: 0.12
Nodes (9): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths() (+1 more)

### Community 63 - "_write_stage"
Cohesion: 0.16
Nodes (8): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_case(), _write_monitor(), _write_stage()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 74 - "build_gci_report.py"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 75 - "FotR/__init__.py"
Cohesion: 0.09
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "legolas/__init__.py"
Cohesion: 0.07
Nodes (8): Census, _vec(), _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), test_detect_format_errors()

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.16
Nodes (9): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+1 more)

### Community 84 - "CODASets"
Cohesion: 0.09
Nodes (5): CODASets, _compressed(), test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.09
Nodes (9): _block_key(), _control_keys(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control(), test_fsp_control() (+1 more)

### Community 89 - "re"
Cohesion: 0.12
Nodes (10): _case_ci_file(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus(), test_patch_line_ignores_indented_lines() (+2 more)

### Community 91 - "LEGOLAS"
Cohesion: 0.10
Nodes (21): LEGOLAS, first_node_fraction(), _bc(), _need(), test_all_formats_agree_on_a_curved_mesh(), test_reference_element_census(), test_reference_element_lands_on_tensor_grid(), test_sphere_hmesh_matches_its_mesh() (+13 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 93 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 96 - "test_legolas_locate.py"
Cohesion: 0.10
Nodes (13): Locate, _newton_hex(), _newton_trilinear(), read_actuator_points(), lagrange(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc() (+5 more)

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 100 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 102 - "read_header"
Cohesion: 0.17
Nodes (4): HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 108 - "._prepare_restart"
Cohesion: 0.17
Nodes (7): _output_stage(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 122 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 124 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 128 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 129 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 133 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 143 - "write_stats_file"
Cohesion: 0.50
Nodes (4): _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **99 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `.create_final_tensor`, `Backpack`, `NUMPYFILEReader`, `CODASingleSets`, `re`, `HDF5reader`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14015151515151514 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `re`, `EarendilsLight`, `LazyRegistry`, `.__getattr__`, `os`, `test_merge_datasets.py`, `.summary_data`, `os`, `test_coda_single_sets.py`, `test_extract_inputs_is_atomic_per_case`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `flow_coda.py`, `_centroids_from_conec`, `test_save_to_npy_round_trips_through_the_numpy_reader`, `.__init__`, `marino2024_casos.py`, `.extract_inputs`, `_write_stage`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 34 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `BaseRing` connect `os` to `EarendilsLight`, `Horses3DRing`, `os`, `Backpack`, `test_rings_gandalf.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._