# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 132 files · ~306,627 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3376 nodes · 7337 edges · 175 communities (88 shown, 87 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 331 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `eef2db2c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CODASets
- Horses3DReader
- gandalf/generate_docs.py
- numpy.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- os
- ARAGORN
- Mesh
- box_mesh
- docs.yml
- test_numpy_reader.py
- test_legolas_census.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- Mesh
- test_legolas_io.py
- Convert
- DictVisualizer
- residuals/coda.py
- PYLOMReader
- pytest
- .extract_inputs
- Horses3DRun
- test_horses3d_monitor.py
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- ViewerServer
- XFoilCase
- test_horses3d.py
- Stream
- Horses3DRing
- CODAStats
- test_sam_greengauss.py
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODASingleSets
- Backpack
- test_rings_horses3d.py
- MonitorServer
- ndarray
- test_rings_gandalf.py
- time
- legolas/generate_docs.py
- _write_control
- ClusterPlotter
- .prepare
- CellBlock
- Solution
- siluetas.py
- HDF5reader
- BaseClusterModel
- test_save_to_npy.py
- MonitorHandle
- LazyRegistry
- DifferentialOperators
- test_legolas_locate.py
- CaseRef
- build_docs.py
- .create_final_tensor
- .__init__
- _select_model_worker
- test_coda_plot_state.py
- FilenamePattern
- Locate
- test_coda_wall_integrals.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- write_horses_file
- _Shortcut
- HorsesLazyField
- _LazyModule
- test_horses2plt.py
- test_earendils_light.py
- .extract_inputs
- rings/horses3d.py
- element_coords
- ._save_result
- CODAResiduals
- Quality
- BaseReader
- .richardson
- test_horses3d_hsol.py
- EarendilsLight
- log_text
- earendils_light.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
- _FakeDB
- Viewer
- ._df_case_idx
- _dedent
- _centroids_from_conec
- .GMM
- _registry_entries
- test_sam_gardener.py
- .get_all_final_residuals
- luminancia
- pack
- test_coda_residuals_consistency.py
- FRODO
- solver_tools/__init__.py
- flujo_svg
- .load
- BaseRing
- os
- _Handler
- test_sam_backpack_fixes.py
- _install_stub_modules
- Mesh
- HorsesHeader
- .restart_stalled_cases
- MonitorServer
- to_nodes
- _FakeReader
- gci_root
- markdown
- _generate_sector
- flow_horses3d.py
- flow_pylom.py
- ._save_models
- quality.py
- viewer.py
- _tam_png
- test_fsp_report_and_load_campaign
- types
- make_solver_repo
- _stage_label
- _vtk_to_pylom_eltype
- fuera_de_doc
- _install_stub_modules
- _Handler
- BaseResiduals
- ._parse_control_file
- flow_numpy.py
- ._infer_geometric_g
- is_finished
- _make_basic_dataset

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 102 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 56 edges
6. `CellBlock` - 45 edges
7. `SAM` - 43 edges
8. `CODAResiduals` - 37 edges
9. `_ring()` - 33 edges
10. `_generate()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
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

## Communities (175 total, 87 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.12
Nodes (5): CODASets, _compressed(), test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable()

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "numpy.py"
Cohesion: 0.05
Nodes (25): test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_drops_variables_missing_in_some_case() (+17 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.08
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.20
Nodes (4): MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.08
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "box_mesh"
Cohesion: 0.07
Nodes (37): lagrange(), read_control_keys(), solution_nodes(), _stats_variables(), box_mesh(), test_duplicates_none_on_a_clean_box(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers() (+29 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "test_legolas_census.py"
Cohesion: 0.11
Nodes (25): read_control_bcs(), read_ini_bcs(), _strip(), hex_face_grid(), box_with_inner(), files(), _levels(), _need() (+17 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.14
Nodes (12): CodaCase, make_case(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log(), test_queued_after_a_prepared_restart() (+4 more)

### Community 18 - "Mesh"
Cohesion: 0.04
Nodes (28): Census, _vec(), cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary() (+20 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.08
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), _bc(), _cgns_node(), _cgns_str() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 22 - "residuals/coda.py"
Cohesion: 0.11
Nodes (9): launch(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+1 more)

### Community 24 - "pytest"
Cohesion: 0.07
Nodes (38): LEGOLAS, first_node_fraction(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk() (+30 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (18): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+10 more)

### Community 26 - "Horses3DRun"
Cohesion: 0.09
Nodes (7): _ends_with_end_marker(), Horses3DRun, _json_safe(), _num(), read_control(), test_read_control_keys_numbers_and_statistics(), test_real_adp_case()

### Community 27 - "test_horses3d_monitor.py"
Cohesion: 0.14
Nodes (20): _case(), _controls(), make_case(), res_row(), run_of(), server(), test_case_rows_are_sent_once_and_reset_on_a_new_version(), test_command_line_entries() (+12 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.12
Nodes (12): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+4 more)

### Community 29 - "build_marca.py"
Cohesion: 0.11
Nodes (21): categorica(), con_tam(), construir(), css_fuentes(), _friso(), friso_solo(), imagotipo(), isotipo() (+13 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.10
Nodes (13): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), read_stats(), _record_bytes() (+5 more)

### Community 35 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 37 - "Stream"
Cohesion: 0.16
Nodes (6): Stream, test_stream_reads_fortran_exponents_and_finds_nan(), test_stream_reads_what_is_appended_and_waits_for_whole_lines(), test_stream_restarts_when_the_file_is_rewritten(), test_stream_thins_its_rows_and_changes_version(), test_surface_and_massflow_streams()

### Community 40 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.12
Nodes (35): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), src(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls() (+27 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (26): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+18 more)

### Community 52 - "time"
Cohesion: 0.07
Nodes (19): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+11 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "_write_control"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 57 - "CellBlock"
Cohesion: 0.05
Nodes (36): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+28 more)

### Community 59 - "siluetas.py"
Cohesion: 0.08
Nodes (26): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+18 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 63 - "MonitorHandle"
Cohesion: 0.15
Nodes (6): launch(), MonitorHandle, _get(), test_launch_runs_the_server_in_its_own_process(), test_monitor_cases_starts_a_background_server(), test_page_config_and_summary()

### Community 66 - "test_legolas_locate.py"
Cohesion: 0.21
Nodes (8): read_actuator_points(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra(), test_read_actuator_points(), test_turbine_actuator_stations()

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (19): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+11 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.21
Nodes (7): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_plot_state_draws_every_case(), test_shape_tells_the_state_apart()

### Community 74 - "Locate"
Cohesion: 0.19
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 75 - "test_coda_wall_integrals.py"
Cohesion: 0.16
Nodes (8): db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall(), _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "write_horses_file"
Cohesion: 0.25
Nodes (12): read_solution(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_selection_reads_requested_elements_in_order(), test_sensor_without_gradients() (+4 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.11
Nodes (9): _collect(), _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it() (+1 more)

### Community 86 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.11
Nodes (14): _block_key(), _block_values(), _control_keys(), _define_blocks(), _defined_zones(), _fmt(), _norm_key(), _quoted() (+6 more)

### Community 88 - "element_coords"
Cohesion: 0.19
Nodes (9): find_solutions(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_surface_files_not_supported() (+1 more)

### Community 91 - "CODAResiduals"
Cohesion: 0.19
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 95 - "test_horses3d_hsol.py"
Cohesion: 0.26
Nodes (6): append_extension(), _stats_arrays(), test_import_needs_numpy_only(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "log_text"
Cohesion: 0.25
Nodes (16): log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value(), test_cauchy_needs_a_full_window(), test_cauchy_window_does_not_cross_into_the_previous_stage() (+8 more)

### Community 101 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (9): find_logs(), _criteria(), _get(), _read_dat(), test_find_logs_sorts_by_job_id(), test_import_needs_the_standard_library_only(), test_launch_runs_the_server_in_its_own_process(), test_monitor_cases_starts_a_background_server() (+1 more)

### Community 106 - "CODASingleReader"
Cohesion: 0.13
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

### Community 107 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 117 - "luminancia"
Cohesion: 0.25
Nodes (8): contraste(), divergente(), _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.12
Nodes (13): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+5 more)

### Community 121 - "FRODO"
Cohesion: 0.08
Nodes (8): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_mesh_map_keys_in_another_form_are_joined_by_value(), test_parse_joins_by_folder_and_records_mesh(), test_residuals_reuse_coda_class(), test_unfinished_case_is_extracted_from_the_stages_it_has(), pylom_file(), test_round_trip_keeps_case_level_variables()

### Community 122 - "solver_tools/__init__.py"
Cohesion: 0.11
Nodes (4): halton(), member(), __getattr__(), xfoil_parser()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 124 - ".load"
Cohesion: 0.22
Nodes (5): primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 125 - "BaseRing"
Cohesion: 0.04
Nodes (15): main(), case_dir(), generate(), root(), state(), submit(), symlog(), BaseRing (+7 more)

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 130 - "test_sam_backpack_fixes.py"
Cohesion: 0.22
Nodes (4): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone(), test_read_horses_hsol_header()

### Community 132 - "Mesh"
Cohesion: 0.05
Nodes (17): merge_points(), read(), _decode(), read(), Boundary, CellBlock, Mesh, test_compare_renumbered_and_other_order() (+9 more)

### Community 133 - "HorsesHeader"
Cohesion: 0.12
Nodes (7): _find_extension(), HorsesHeader, read_extension(), read_header(), test_header_fields(), test_not_a_horses_file(), test_real_adp_fsp_with_mass_flow_statistics()

### Community 136 - "to_nodes"
Cohesion: 0.29
Nodes (3): to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_to_nodes_local_order()

### Community 137 - "_FakeReader"
Cohesion: 0.29
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 138 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 141 - "_generate_sector"
Cohesion: 0.40
Nodes (5): _generate_sector(), test_fsp_keeps_periodic_pair_coupled_bcs_and_their_monitors(), test_fsp_warns_when_the_mass_flow_controller_may_act(), test_fsp_without_keep_zones_is_all_inflow(), test_monitor_numbers_with_a_gap_are_an_error()

### Community 145 - "quality.py"
Cohesion: 0.12
Nodes (10): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths() (+2 more)

### Community 146 - "viewer.py"
Cohesion: 0.13
Nodes (8): worst_cells(), _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info()

### Community 148 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 151 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), sector(), test_submit_cases_checks_the_repository()

## Knowledge Gaps
- **87 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `CODASets`, `Horses3DReader`, `test_sam_backpack_fixes.py`, `DictVisualizer`, `residuals/coda.py`, `pytest`, `Weapons`, `BaseSets`, `test_sam_greengauss.py`, `Backpack`, `CODASingleSets`, `CellBlock`, `HDF5reader`, `DifferentialOperators`, `.create_final_tensor`, `.__init__`, `test_coda_wall_integrals.py`, `BaseReader`, `EarendilsLight`, `CODASingleReader`, `test_sam_gardener.py`, `test_coda_residuals_consistency.py`, `FRODO`, `BaseRing`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.12418300653594772 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `LazyRegistry`, `EarendilsLight`, `numpy.py`, `test_merge_datasets.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `flow_coda.py`, `os`, `CODASingleReader`, `flow_horses3d.py`, `flow_pylom.py`, `_centroids_from_conec`, `flow_numpy.py`, `residuals/coda.py`, `.extract_inputs`, `test_coda_single.py`, `BaseRing`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._