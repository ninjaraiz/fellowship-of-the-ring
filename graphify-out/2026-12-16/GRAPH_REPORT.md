# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 132 files · ~306,627 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3254 nodes · 7061 edges · 177 communities (81 shown, 96 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 309 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8633ab43`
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
- json
- docs.yml
- test_numpy_reader.py
- Census
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- Mesh
- test_legolas_io.py
- Convert
- DictVisualizer
- ._prepare_restart
- PYLOMReader
- LEGOLAS
- .extract_inputs
- test_legolas_quality.py
- NUMPYReader
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- ViewerServer
- XFoilCase
- test_horses3d.py
- box_mesh
- Horses3DRing
- CODAStats
- numpy.py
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
- viewer.py
- legolas/generate_docs.py
- _write_control
- ClusterPlotter
- gimli.py
- CellBlock
- Solution
- siluetas.py
- HDF5reader
- BaseClusterModel
- test_save_to_npy.py
- GANDALF
- LazyRegistry
- DifferentialOperators
- legolas/__init__.py
- CaseRef
- build_docs.py
- .create_final_tensor
- _select_model_worker
- test_coda_plot_state.py
- FilenamePattern
- Locate
- hex_face_grid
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
- CODAResiduals
- Quality
- BaseReader
- test_legolas_convert.py
- CODAReader
- EarendilsLight
- log_text
- earendils_light.py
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
- argparse
- pack
- BaseSets
- test_coda_residuals_consistency.py
- FRODO
- subprocess
- flujo_svg
- marino2024_casos.py
- BaseRing
- os
- _Handler
- _cresta_fila
- _install_stub_modules
- HorsesHeader
- .fit
- BaseStats
- vectorizar.py
- fig2_sampling.py
- test_sam_hdf5reader.py
- read
- _generate_sector
- naca4
- _linear_jacobian
- worst_cells
- _tam_png
- compania
- types
- make_solver_repo
- _stage_label
- is_loaded
- _vtk_to_pylom_eltype
- fuera_de_doc
- _install_stub_modules
- _Handler
- ._parse_control_file
- .save_to_h5
- FotR/__init__.py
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
7. `SAM` - 43 edges
8. `CODAResiduals` - 37 edges
9. `_ring()` - 33 edges
10. `_generate()` - 32 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `test_plot_state_calculation_is_gone()` --uses--> `CODAResiduals`  [INFERRED]
  FotR/tests/test_coda_residuals_consistency.py → FotR/characters/residuals/coda.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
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

## Communities (177 total, 96 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.10
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "numpy.py"
Cohesion: 0.04
Nodes (30): CODASingleStats, gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently() (+22 more)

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
Cohesion: 0.09
Nodes (3): BaseResiduals, SAM, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "json"
Cohesion: 0.15
Nodes (17): solution_nodes(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_series_lists_complete_autosaves_of_one_order(), test_show_reads_the_solution_in_the_server_process() (+9 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.14
Nodes (29): _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_define_subset_overwrite() (+21 more)

### Community 13 - "Census"
Cohesion: 0.08
Nodes (8): read_control_bcs(), read_ini_bcs(), _strip(), Census, _vec(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (14): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+6 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.14
Nodes (12): CodaCase, make_case(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log(), test_queued_after_a_prepared_restart() (+4 more)

### Community 18 - "Mesh"
Cohesion: 0.06
Nodes (26): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+18 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.08
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), _bc(), _cgns_node(), _cgns_str() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 22 - "._prepare_restart"
Cohesion: 0.17
Nodes (5): _output_stage(), _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option()

### Community 24 - "LEGOLAS"
Cohesion: 0.06
Nodes (41): LEGOLAS, Boundary, CellBlock, first_node_fraction(), box_with_inner(), files(), _levels(), _need() (+33 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "test_legolas_quality.py"
Cohesion: 0.16
Nodes (14): mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_left_handed_blocks_are_turned_round(), test_non_affine_volume_is_exact() (+6 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.10
Nodes (15): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _rewrite_metadata(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_keys_in_another_form_are_joined_by_value() (+7 more)

### Community 29 - "build_marca.py"
Cohesion: 0.09
Nodes (29): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+21 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.08
Nodes (17): _field(), _find_extension(), find_solutions(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_extension(), read_header() (+9 more)

### Community 33 - "ViewerServer"
Cohesion: 0.09
Nodes (4): _load_fields(), main(), _solution_info(), ViewerServer

### Community 35 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 37 - "box_mesh"
Cohesion: 0.13
Nodes (19): box_mesh(), _get(), server(), test_an_internal_error_is_a_500_and_the_server_goes_on(), test_better_is_checked_in_both_kinds_of_field(), test_big_zones_start_hidden(), test_cell_info_neighbours_and_boundaries(), test_decimation_respects_the_budget() (+11 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (5): Horses3DRing, test_fsp_report_and_load_campaign(), test_submit_cases_in_a_new_session(), _uniform(), _write_hsol()

### Community 40 - "numpy.py"
Cohesion: 0.08
Nodes (18): edge_contour(), _arc(), _hex_directional(), _stats_variables(), primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_read_horses_hsol_header() (+10 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.13
Nodes (35): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined() (+27 more)

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (22): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+14 more)

### Community 52 - "viewer.py"
Cohesion: 0.06
Nodes (13): _label_better(), launch(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _parse_date(), _py_signature(), launch() (+5 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "_write_control"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "CellBlock"
Cohesion: 0.08
Nodes (19): detail(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name() (+11 more)

### Community 59 - "siluetas.py"
Cohesion: 0.25
Nodes (15): _anillos(), aragorn(), arco(), caminante(), circ(), ell(), frodo(), gandalf() (+7 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 63 - "GANDALF"
Cohesion: 0.09
Nodes (4): main(), GANDALF, test_facade_delegates_and_blocks_backpack(), test_gandalf_facade_needs_no_stages()

### Community 66 - "legolas/__init__.py"
Cohesion: 0.09
Nodes (15): read_actuator_points(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _edge_lengths(), read_control_keys(), bulged_pair() (+7 more)

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (21): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+13 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.33
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 74 - "Locate"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 75 - "hex_face_grid"
Cohesion: 0.14
Nodes (9): _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), _trilinear_inverse() (+1 more)

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.09
Nodes (33): read_solution(), to_nodes(), append_extension(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), _stats_arrays() (+25 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.09
Nodes (15): _block_key(), _block_values(), _control_keys(), _define_blocks(), _defined_zones(), _fmt(), _norm_key(), _quoted() (+7 more)

### Community 91 - "CODAResiduals"
Cohesion: 0.18
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 95 - "test_legolas_convert.py"
Cohesion: 0.26
Nodes (11): curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_vtk_tables_match_vtk(), test_vtm_has_the_volume_and_one_block_per_boundary(), test_vtu_lagrange_is_read_back_by_vtk() (+3 more)

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "log_text"
Cohesion: 0.25
Nodes (16): log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value(), test_cauchy_needs_a_full_window(), test_cauchy_window_does_not_cross_into_the_previous_stage() (+8 more)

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

### Community 117 - "argparse"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.09
Nodes (17): case_ci_file(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns() (+9 more)

### Community 121 - "FRODO"
Cohesion: 0.07
Nodes (12): log(), run(), log(), run(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_is_loaded_and_used() (+4 more)

### Community 122 - "subprocess"
Cohesion: 0.08
Nodes (6): _current_slurm_cluster(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus(), __getattr__(), xfoil_parser()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 124 - "marino2024_casos.py"
Cohesion: 0.31
Nodes (7): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), key()

### Community 125 - "BaseRing"
Cohesion: 0.06
Nodes (6): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), test_job_name_pairs_and_fallback()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 130 - "_cresta_fila"
Cohesion: 0.28
Nodes (5): _bajo_cresta(), compania_imagen(), _cresta_fila(), friso_imagen(), personaje_imagen()

### Community 138 - "test_sam_hdf5reader.py"
Cohesion: 0.29
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 141 - "_generate_sector"
Cohesion: 0.40
Nodes (5): _generate_sector(), test_fsp_keep_errors_before_writing(), test_fsp_warns_when_the_mass_flow_controller_may_act(), test_fsp_without_keep_zones_is_all_inflow(), test_monitor_numbers_with_a_gap_are_an_error()

### Community 151 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), sector(), src()

### Community 182 - "FotR/__init__.py"
Cohesion: 0.11
Nodes (7): log(), run(), juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__()

## Knowledge Gaps
- **96 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `CODASets`, `Horses3DReader`, `test_sam_hdf5reader.py`, `pytest`, `DictVisualizer`, `Weapons`, `BaseSets`, `numpy.py`, `Backpack`, `CODASingleSets`, `FotR/__init__.py`, `HDF5reader`, `DifferentialOperators`, `.create_final_tensor`, `BaseReader`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `test_sam_gardener.py`, `BaseSets`, `test_coda_residuals_consistency.py`, `FRODO`, `BaseRing`?**
  _High betweenness centrality (0.178) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.10153846153846154 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `LEGOLAS` connect `LEGOLAS` to `legolas/__init__.py`, `test_legolas_quality.py`, `box_mesh`, `Locate`, `json`, `Viewer`, `Census`, `CellBlock`, `Mesh`, `test_legolas_io.py`, `Convert`, `FotR/__init__.py`, `Solution`, `Quality`, `test_legolas_convert.py`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._