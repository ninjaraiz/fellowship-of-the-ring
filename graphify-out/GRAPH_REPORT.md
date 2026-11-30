# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 115 files · ~238,438 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 255 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2984 nodes · 6424 edges · 172 communities (74 shown, 98 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 285 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0a4edcf4`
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
- pandas
- ARAGORN
- Mesh
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- legolas/__init__.py
- test_coda_subsets.py
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- box_mesh
- Census
- GANDALF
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
- BaseRing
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
- rings/coda.py
- ndarray
- CODAResiduals
- MonitorHandle
- legolas/generate_docs.py
- PYLOMReader
- ClusterPlotter
- gimli.py
- CODASingleReader
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- test_legolas_locate.py
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- Quality
- .create_final_tensor
- CODASingleStats
- _select_model_worker
- NUMPYFILEReader
- FilenamePattern
- subprocess
- _FakeDB
- GIMLI
- server
- frodo_sam/generate_docs.py
- .fit
- _Shortcut
- test_coda_residuals_consistency.py
- HorsesLazyField
- _LazyModule
- test_earendils_light.py
- rings/horses3d.py
- CODAReader
- _restart_script_text
- numpy.py
- test_sam_backpack_fixes.py
- sets/horses3d.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- PYLOMSets
- types
- .__init__
- .surface_derivative
- flow_numpy.py
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- _registry_entries
- .restart_stalled_cases
- pytest
- _centroids_from_conec
- parametrize
- test_fsp_report_and_load_campaign
- .save_to_h5
- gci_root
- FotR/__init__.py
- _set_sbatch_option
- _script_from_sh
- test_richardson_recovers_a_known_order
- _slurm_active_workdirs
- test_extract_inputs_is_atomic_per_case
- _collect
- parametrize
- test_horses3d_hsol.py
- test_sets_imports_without_pylom
- test_case_ref_rereads_when_nothing_is_materialised
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios
- _stage_label
- is_loaded

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 82 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 37 edges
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

## Communities (172 total, 98 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.17
Nodes (14): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+6 more)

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
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "pandas"
Cohesion: 0.10
Nodes (4): _current_slurm_cluster(), _sbatch(), SAM, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 9 - "Mesh"
Cohesion: 0.05
Nodes (27): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+19 more)

### Community 10 - "CODAStats"
Cohesion: 0.08
Nodes (4): CODAStats, _db(), test_per_case_tables_carry_the_df_cases_number(), reader()

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "legolas/__init__.py"
Cohesion: 0.11
Nodes (9): _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian(), _edge_lengths(), solution_nodes() (+1 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.05
Nodes (12): _install_stub_modules(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+4 more)

### Community 16 - "CellBlock"
Cohesion: 0.04
Nodes (29): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+21 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+13 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "box_mesh"
Cohesion: 0.08
Nodes (32): box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution(), test_series_lists_complete_autosaves_of_one_order() (+24 more)

### Community 24 - "GANDALF"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 25 - "viewer.py"
Cohesion: 0.07
Nodes (9): worst_cells(), _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info() (+1 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.08
Nodes (27): read_control_bcs(), read_ini_bcs(), _strip(), Boundary, hex_face_grid(), box_with_inner(), files(), _levels() (+19 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.11
Nodes (11): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+3 more)

### Community 30 - "Weapons"
Cohesion: 0.07
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (14): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), read_stats() (+6 more)

### Community 33 - "FRODO"
Cohesion: 0.06
Nodes (26): FRODO, gci_root(), test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases() (+18 more)

### Community 35 - "ViewerServer"
Cohesion: 0.07
Nodes (3): pack(), _Handler, ViewerServer

### Community 36 - "BaseRing"
Cohesion: 0.10
Nodes (3): BaseRing, test_expand_nodelist(), test_job_name_pairs_and_fallback()

### Community 37 - "BaseReader"
Cohesion: 0.10
Nodes (6): BaseReader, db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall()

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (3): Horses3DRing, _quoted(), test_submit_cases_in_a_new_session()

### Community 39 - "Resolution"
Cohesion: 0.11
Nodes (4): _arc(), _hex_directional(), Resolution, test_skin_friction()

### Community 40 - "element_coords"
Cohesion: 0.16
Nodes (10): find_solutions(), read_header(), element_coords(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_not_a_horses_file() (+2 more)

### Community 42 - "Backpack"
Cohesion: 0.07
Nodes (4): Backpack, _binop(), _resolve_callable(), _to_value()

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
Cohesion: 0.17
Nodes (29): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped() (+21 more)

### Community 49 - "rings/coda.py"
Cohesion: 0.17
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "test_legolas_locate.py"
Cohesion: 0.21
Nodes (7): read_actuator_points(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra(), test_read_actuator_points()

### Community 63 - "_write_stage"
Cohesion: 0.14
Nodes (7): gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_stage(), pylom_file(), test_round_trip_keeps_case_level_variables()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 73 - "FilenamePattern"
Cohesion: 0.05
Nodes (4): pattern_pocket, pattern_pocket_ant, FilenamePattern, FilenamePattern

### Community 74 - "subprocess"
Cohesion: 0.11
Nodes (12): thrust_model_A(), build(), build_cells(), code(), execute_notebook(), export_html(), main(), md() (+4 more)

### Community 75 - "_FakeDB"
Cohesion: 0.20
Nodes (15): CODASets, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx() (+7 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.09
Nodes (10): _case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+2 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control() (+3 more)

### Community 89 - "_restart_script_text"
Cohesion: 0.33
Nodes (4): _patch_line(), _restart_script_text(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name()

### Community 91 - "numpy.py"
Cohesion: 0.09
Nodes (26): first_node_fraction(), test_primitive_variables_free_stream(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed(), test_report_and_fields(), test_show_ships_fields_to_the_server_process() (+18 more)

### Community 92 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 94 - "sets/horses3d.py"
Cohesion: 0.13
Nodes (8): case_dir(), generate(), root(), state(), submit(), _slurm_cluster(), __getattr__(), xfoil_parser()

### Community 96 - "test_legolas_locate.py"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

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
Cohesion: 0.17
Nodes (4): _output_stage(), _slurm_node_cpus(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 116 - "pytest"
Cohesion: 0.08
Nodes (37): LEGOLAS, curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+29 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 122 - "parametrize"
Cohesion: 0.16
Nodes (7): _fake_sbatch(), test_round_trip_of_the_g_in_the_mesh_name(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order(), _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 123 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 125 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - "FotR/__init__.py"
Cohesion: 0.09
Nodes (4): symlog(), __getattr__(), _load(), __getattr__()

### Community 140 - "parametrize"
Cohesion: 0.33
Nodes (4): make_mesh(), make_solver_repo(), repo(), src()

### Community 143 - "test_horses3d_hsol.py"
Cohesion: 0.16
Nodes (10): primitive_variables(), gl_nodes(), _stats_arrays(), test_import_needs_numpy_only(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), test_real_fan_selection_only() (+2 more)

## Knowledge Gaps
- **98 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `pandas` to `FRODO`, `Horses3DReader`, `DictVisualizer`, `BaseRing`, `DifferentialOperators`, `.create_final_tensor`, `NUMPYFILEReader`, `Backpack`, `Weapons`, `HDF5reader`, `FotR/__init__.py`, `BaseSets`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05240549828178694 - nodes in this community are weakly interconnected._
- **Why does `Weapons` connect `Weapons` to `.create_final_tensor`, `pandas`, `Backpack`, `.surface_derivative`, `.GMM`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `BaseReader`, `parametrize`, `pandas`, `test_rings_horses3d.py`, `test_horses2plt.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._