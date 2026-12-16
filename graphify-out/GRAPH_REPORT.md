# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 128 files · ~297,163 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3214 nodes · 6952 edges · 198 communities (81 shown, 117 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 316 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3b18bcc9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- CODASets
- Horses3DReader
- gandalf/generate_docs.py
- test_coda_single_sets.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- os
- ARAGORN
- Mesh
- box_mesh
- docs.yml
- test_numpy_reader.py
- topology.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- _Handler
- test_legolas_io.py
- Convert
- DictVisualizer
- BaseReader
- LEGOLAS
- .extract_inputs
- numpy.py
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- viewer.py
- XFoilCase
- test_horses3d.py
- CellBlock
- Horses3DRing
- CODAStats
- test_legolas_solution.py
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODASingleSets
- Backpack
- test_rings_horses3d.py
- read_solution
- ndarray
- test_rings_gandalf.py
- subprocess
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
- GANDALF
- LazyRegistry
- DifferentialOperators
- frodo.py
- CaseRef
- build_docs.py
- .create_final_tensor
- _select_model_worker
- test_coda_plot_state.py
- FilenamePattern
- Locate
- marino2024_casos.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- test_horses3d_hsol.py
- _Shortcut
- HorsesLazyField
- _LazyModule
- test_horses2plt.py
- test_earendils_light.py
- .extract_inputs
- rings/horses3d.py
- test_pylom_fixes.py
- ._save_result
- test_coda_residuals_plot.py
- make_solver_repo
- test_sam_hdf5reader.py
- CODASingleStats
- fig2_sampling.py
- CODAReader
- EarendilsLight
- .load
- luminancia
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- _FakeDB
- Viewer
- ._df_case_idx
- MonitorHandle
- _dedent
- markdown
- .GMM
- _registry_entries
- FotR/__init__.py
- coda_log.py
- BaseReader
- ._normalise_cases_idx
- test_coda_residuals_consistency.py
- FRODO
- sets/horses3d.py
- flujo_svg
- BaseRing
- os
- _tam_png
- test_richardson_recovers_a_known_order
- .get_all_final_residuals
- _install_stub_modules
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- read_header
- test_sets_imports_without_pylom
- test_case_ref_rereads_when_nothing_is_materialised
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_sam_backpack_fixes.py
- test_sam_greengauss.py
- gci_root
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios
- ._save_models
- test_fsp_report_and_load_campaign
- types
- _vtk_to_pylom_eltype
- fuera_de_doc
- _install_stub_modules
- _Handler
- _cases
- find_solutions
- ._parse_control_file
- ._job_name
- .save_to_h5
- flow_horses3d.py
- flow_pylom.py
- ._infer_geometric_g
- is_finished
- _make_basic_dataset
- _collect

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 102 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 56 edges
6. `CellBlock` - 45 edges
7. `SAM` - 44 edges
8. `_ring()` - 33 edges
9. `CODAResiduals` - 32 edges
10. `_generate()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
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

## Communities (198 total, 117 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.10
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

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
Cohesion: 0.08
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.09
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "box_mesh"
Cohesion: 0.12
Nodes (23): zone_faces(), box_mesh(), _get(), server(), test_an_internal_error_is_a_500_and_the_server_goes_on(), test_better_is_checked_in_both_kinds_of_field(), test_big_zones_start_hidden(), test_cell_info_neighbours_and_boundaries() (+15 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.05
Nodes (23): Census, _vec(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+15 more)

### Community 14 - "pytest"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (4): CodaLog, _finite(), test_a_file_that_shrinks_is_read_again(), test_incremental_reads_match_a_full_read()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (15): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_diverged_cancelled_and_error(), test_finished_and_limit(), test_live_rate_and_eta() (+7 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.08
Nodes (30): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+22 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 23 - "BaseReader"
Cohesion: 0.08
Nodes (3): cp_crit(), BaseReader, PYLOMReader

### Community 24 - "LEGOLAS"
Cohesion: 0.09
Nodes (27): read_control_bcs(), read_ini_bcs(), _strip(), Boundary, hex_face_grid(), box_with_inner(), files(), _levels() (+19 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "numpy.py"
Cohesion: 0.06
Nodes (57): LEGOLAS, first_node_fraction(), test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube() (+49 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.08
Nodes (19): CODASingleReader, _centroids_from_conec(), gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry() (+11 more)

### Community 29 - "build_marca.py"
Cohesion: 0.11
Nodes (21): categorica(), con_tam(), construir(), css_fuentes(), _friso(), friso_solo(), imagotipo(), isotipo() (+13 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (11): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches() (+3 more)

### Community 33 - "viewer.py"
Cohesion: 0.04
Nodes (12): _angles(), Quality, worst_cells(), pack(), _label_better(), _load_fields(), main(), _normalise_fields() (+4 more)

### Community 35 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 37 - "CellBlock"
Cohesion: 0.06
Nodes (14): merge_points(), read(), _decode(), read(), _newton_trilinear(), read_actuator_points(), CellBlock, test_watertight_flags_cells_touching_along_an_edge() (+6 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.12
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "test_legolas_solution.py"
Cohesion: 0.07
Nodes (27): _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian(), _arc(), _edge_lengths() (+19 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.11
Nodes (38): _define_blocks(), _fake_sbatch(), _generate(), _generate_sector(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error() (+30 more)

### Community 49 - "read_solution"
Cohesion: 0.22
Nodes (7): read_solution(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_adp_fsp_with_mass_flow_statistics(), test_real_fan_selection_only(), test_real_sphere(), test_to_nodes_local_order()

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.18
Nodes (17): _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign(), test_compute_param_formula_and_rejection(), test_compute_param_requires_define_first() (+9 more)

### Community 52 - "subprocess"
Cohesion: 0.11
Nodes (14): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+6 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "_write_control"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 57 - "CellBlock"
Cohesion: 0.05
Nodes (28): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+20 more)

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (19): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+11 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.33
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 75 - "marino2024_casos.py"
Cohesion: 0.33
Nodes (7): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), key()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.17
Nodes (19): append_extension(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+11 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.16
Nodes (6): _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.07
Nodes (14): _block_key(), _block_values(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info() (+6 more)

### Community 91 - "test_coda_residuals_plot.py"
Cohesion: 0.21
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.29
Nodes (5): make_solver_repo(), repo(), sector(), src(), test_submit_cases_checks_the_repository()

### Community 93 - "test_sam_hdf5reader.py"
Cohesion: 0.29
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 97 - "EarendilsLight"
Cohesion: 0.11
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - ".load"
Cohesion: 0.18
Nodes (8): primitive_variables(), read_stats(), _selection(), _stats_arrays(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 100 - "luminancia"
Cohesion: 0.25
Nodes (8): contraste(), divergente(), _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (18): _criteria(), _get(), log_text(), read_log(), stage_text(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value(), test_cauchy_needs_a_full_window() (+10 more)

### Community 107 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 110 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "FotR/__init__.py"
Cohesion: 0.10
Nodes (8): juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__(), _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 116 - "coda_log.py"
Cohesion: 0.17
Nodes (4): find_logs(), _parse_date(), _py_signature(), test_find_logs_sorts_by_job_id()

### Community 118 - "._normalise_cases_idx"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.11
Nodes (14): case_ci_file(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns() (+6 more)

### Community 121 - "FRODO"
Cohesion: 0.07
Nodes (10): log(), run(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used(), test_mesh_map_keys_in_another_form_are_joined_by_value() (+2 more)

### Community 122 - "sets/horses3d.py"
Cohesion: 0.10
Nodes (6): main(), __getattr__(), xfoil_parser(), _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 125 - "BaseRing"
Cohesion: 0.07
Nodes (5): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 132 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 133 - "read_header"
Cohesion: 0.12
Nodes (6): _find_extension(), HorsesHeader, read_extension(), read_header(), test_header_fields(), test_not_a_horses_file()

### Community 141 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 143 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 148 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 176 - "_cases"
Cohesion: 0.47
Nodes (5): CODASingleRing, _cases(), test_single_duplicate_basenames_rejected(), test_single_mesh_validation(), test_single_per_case_mesh_and_map()

## Knowledge Gaps
- **117 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `CODASets`, `Horses3DReader`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `DictVisualizer`, `numpy.py`, `test_coda_single.py`, `Weapons`, `BaseSets`, `Backpack`, `CODASingleSets`, `HDF5reader`, `DifferentialOperators`, `frodo.py`, `.create_final_tensor`, `test_coda_residuals_plot.py`, `test_sam_hdf5reader.py`, `CODAReader`, `EarendilsLight`, `FotR/__init__.py`, `BaseReader`, `test_coda_residuals_consistency.py`, `FRODO`, `sets/horses3d.py`, `BaseRing`?**
  _High betweenness centrality (0.185) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.10153846153846154 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `CODAResiduals` connect `test_coda_residuals_plot.py` to `frodo.py`, `.get_all_final_residuals`, `.__init__`, `test_coda_restart.py`, `os`, `test_coda_monitor.py`, `Horses3DResiduals`, `server`, `test_coda_residuals_consistency.py`, `FRODO`, `test_coda_single.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._