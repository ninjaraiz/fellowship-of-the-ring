# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 114 files · ~237,839 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 254 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2972 nodes · 6386 edges · 161 communities (77 shown, 84 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 279 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e4698ab6`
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
- pandas
- ARAGORN
- scene.py
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- quality.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- box_mesh
- topology.py
- CellBlock
- viewer.py
- test_horses2plt.py
- LEGOLAS
- CaseRef
- .extract_inputs
- Weapons
- BaseSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- rings/horses3d.py
- BaseReader
- Horses3DRing
- Resolution
- element_coords
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- test_legolas_convert.py
- ndarray
- CODAResiduals
- MonitorHandle
- legolas/generate_docs.py
- PYLOMReader
- ClusterPlotter
- .prepare
- CODASingleReader
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- read
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- Quality
- .create_final_tensor
- _select_model_worker
- .to_tecplot
- FilenamePattern
- build_gci_report.py
- _FakeDB
- GIMLI
- server
- frodo_sam/generate_docs.py
- census.py
- _Shortcut
- test_coda_residuals_consistency.py
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- rings/horses3d.py
- CODAReader
- os
- .surface_derivative
- test_sam_backpack_fixes.py
- test_sam_gardener.py
- solver_tools/__init__.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- NUMPYFILEReader
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- .extract_inputs
- PYLOMSets
- types
- read_mesh
- ._save_figures
- test_import_needs_numpy_only
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- Horses3DSets
- _registry_entries
- .restart_stalled_cases
- Mesh
- _install_stub_modules
- _centroids_from_conec
- _restart_script_text
- select_files
- .save_to_h5
- flow_numpy.py
- FotR/__init__.py
- _StubReader
- register_model
- _slurm_active_workdirs
- control_text
- mesh_for
- test_extract_inputs_is_atomic_per_case
- stage
- make_mesh
- reader
- read_stats
- ._monitor_folders
- test_fsp_report_and_load_campaign
- primitive_variables

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 82 edges
3. `Horses3DReader` - 70 edges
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
- `test_round_trip_keeps_case_level_variables()` --calls--> `FRODO`  [INFERRED]
  FotR/tests/test_pylom_fixes.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (161 total, 84 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.22
Nodes (14): read_solution(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_incomplete_file(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_selection_reads_requested_elements_in_order() (+6 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "numpy.py"
Cohesion: 0.03
Nodes (54): first_node_fraction(), CODASingleSets, CODASingleStats, gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables() (+46 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (6): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_monitor_cases_starts_a_background_server(), test_no_case_is_an_error()

### Community 7 - "pandas"
Cohesion: 0.11
Nodes (3): SAM, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 9 - "scene.py"
Cohesion: 0.10
Nodes (16): cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary(), section_faces(), _tris_per_face() (+8 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "quality.py"
Cohesion: 0.09
Nodes (11): _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian(), _arc(), _edge_lengths() (+3 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (28): test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises() (+20 more)

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (3): thrust_model_A(), CodaLog, _finite()

### Community 16 - "CellBlock"
Cohesion: 0.06
Nodes (26): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+18 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (25): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+17 more)

### Community 19 - "numpy.py"
Cohesion: 0.10
Nodes (27): _bc(), _cgns_node(), _cgns_str(), _face_rows(), _grid(), _inverse(), _need(), _neighbour() (+19 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "box_mesh"
Cohesion: 0.09
Nodes (33): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+25 more)

### Community 23 - "topology.py"
Cohesion: 0.07
Nodes (12): Census, _vec(), all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys() (+4 more)

### Community 24 - "CellBlock"
Cohesion: 0.17
Nodes (8): _newton_trilinear(), read_actuator_points(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_read_actuator_points(), test_turbine_actuator_stations()

### Community 25 - "viewer.py"
Cohesion: 0.08
Nodes (8): _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info(), Viewer

### Community 26 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 27 - "LEGOLAS"
Cohesion: 0.14
Nodes (21): LEGOLAS, box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case(), test_check_bcs_finds_each_problem(), test_check_bcs_type_100_on_the_skin_and_missing_ini() (+13 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.11
Nodes (10): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+2 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.14
Nodes (7): HorsesLayout, IncompleteFileError, _layout_from_size(), _record_bytes(), _sample_matches(), scan(), _walk()

### Community 33 - "FRODO"
Cohesion: 0.06
Nodes (26): FRODO, gci_root(), test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases() (+18 more)

### Community 35 - "ViewerServer"
Cohesion: 0.07
Nodes (3): pack(), _Handler, ViewerServer

### Community 36 - "rings/horses3d.py"
Cohesion: 0.05
Nodes (10): symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _defined_zones(), _referenced_zones(), _strip_comment() (+2 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.11
Nodes (5): Horses3DRing, is_finished(), test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "element_coords"
Cohesion: 0.16
Nodes (8): find_solutions(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_surface_files_not_supported(), uniform_case()

### Community 42 - "Backpack"
Cohesion: 0.10
Nodes (4): Backpack, _binop(), _resolve_callable(), _to_value()

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.24
Nodes (8): _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns(), _write_monitor()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.14
Nodes (30): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+22 more)

### Community 49 - "test_legolas_convert.py"
Cohesion: 0.26
Nodes (11): curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_vtk_tables_match_vtk(), test_vtm_has_the_volume_and_one_block_per_boundary(), test_vtu_lagrange_is_read_back_by_vtk() (+3 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "read"
Cohesion: 0.20
Nodes (6): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), test_detect_format_errors()

### Community 63 - "_write_stage"
Cohesion: 0.14
Nodes (7): gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_stage(), pylom_file(), test_round_trip_keeps_case_level_variables()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 67 - "Quality"
Cohesion: 0.11
Nodes (3): _angles(), Quality, worst_cells()

### Community 72 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 73 - "FilenamePattern"
Cohesion: 0.05
Nodes (4): pattern_pocket, pattern_pocket_ant, FilenamePattern, FilenamePattern

### Community 74 - "build_gci_report.py"
Cohesion: 0.20
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 75 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "census.py"
Cohesion: 0.19
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.16
Nodes (9): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+1 more)

### Community 84 - "CODASets"
Cohesion: 0.13
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.11
Nodes (9): _collect(), _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it() (+1 more)

### Community 87 - "rings/horses3d.py"
Cohesion: 0.09
Nodes (9): _block_key(), _control_keys(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control(), test_fsp_control() (+1 more)

### Community 89 - "os"
Cohesion: 0.07
Nodes (12): launch(), _case_ci_file(), _current_slurm_cluster(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_node_cpus(), _slurm_cluster() (+4 more)

### Community 91 - "test_sam_backpack_fixes.py"
Cohesion: 0.22
Nodes (4): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone(), test_read_horses_hsol_header()

### Community 92 - "test_sam_gardener.py"
Cohesion: 0.60
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 102 - "read_header"
Cohesion: 0.17
Nodes (4): HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (22): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+14 more)

### Community 108 - "read_mesh"
Cohesion: 0.20
Nodes (7): _field(), read_mesh(), _read_records(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only(), test_real_sphere()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - ".restart_stalled_cases"
Cohesion: 0.33
Nodes (3): _output_stage(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 116 - "Mesh"
Cohesion: 0.06
Nodes (13): merge_points(), read(), _decode(), read(), Boundary, CellBlock, Mesh, test_compare_renumbered_and_other_order() (+5 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 122 - "_restart_script_text"
Cohesion: 0.33
Nodes (4): _patch_line(), _restart_script_text(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name()

### Community 123 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 126 - "FotR/__init__.py"
Cohesion: 0.09
Nodes (8): main(), case_dir(), generate(), root(), state(), submit(), _load(), __getattr__()

### Community 140 - "make_mesh"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 143 - "read_stats"
Cohesion: 0.32
Nodes (6): read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 146 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 151 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 159 - "primitive_variables"
Cohesion: 0.50
Nodes (3): primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible()

## Knowledge Gaps
- **84 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `pandas` to `FRODO`, `Horses3DReader`, `DictVisualizer`, `NUMPYFILEReader`, `rings/horses3d.py`, `DifferentialOperators`, `.create_final_tensor`, `Backpack`, `Weapons`, `HDF5reader`, `FotR/__init__.py`, `BaseSets`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05240549828178694 - nodes in this community are weakly interconnected._
- **Why does `CODASingleReader` connect `CODASingleReader` to `.load_vtu_from_stage`, `FRODO`, `pandas`, `test_extract_inputs_is_atomic_per_case`, `PYLOMReader`, `CODAReader`, `.read_case_geometry`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Weapons` connect `Weapons` to `.create_final_tensor`, `pandas`, `CODASingleSets`, `UnstructuredGrid`, `.surface_derivative`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._