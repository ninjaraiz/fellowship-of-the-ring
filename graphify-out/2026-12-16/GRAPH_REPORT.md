# Graph Report - fellowship-of-the-ring  (2026-12-15)

## Corpus Check
- 128 files · ~291,305 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3190 nodes · 6884 edges · 183 communities (80 shown, 103 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 314 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6217311c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _FakeDB
- Horses3DReader
- gandalf/generate_docs.py
- test_coda_single_sets.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- os
- ARAGORN
- Mesh
- docs.yml
- test_numpy_reader.py
- Mesh
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- CODASingleSets
- test_legolas_io.py
- Convert
- CaseRef
- PYLOMReader
- LEGOLAS
- .extract_inputs
- numpy.py
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- test_coda_residuals_consistency.py
- legolas/__init__.py
- Horses3DRing
- CODAStats
- pytest
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- read_solution
- ndarray
- test_rings_gandalf.py
- subprocess
- legolas/generate_docs.py
- test_coda_plot_state.py
- ClusterPlotter
- gimli.py
- CellBlock
- Solution
- siluetas.py
- HDF5reader
- BaseClusterModel
- FotR/__init__.py
- GANDALF
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- Locate
- build_docs.py
- .create_final_tensor
- test_save_to_npy.py
- _select_model_worker
- test_legolas_convert.py
- FilenamePattern
- .__init__
- viewer.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- test_horses3d_hsol.py
- _Shortcut
- HorsesLazyField
- _LazyModule
- test_horses2plt.py
- test_earendils_light.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- .generate_folders
- test_horses3d.py
- ._save_result
- _write_control
- make_solver_repo
- .extract_inputs
- aragorn.py
- BaseStats
- CODAReader
- EarendilsLight
- test_real_sphere
- luminancia
- .do_GET
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- Viewer
- BaseReader
- MonitorHandle
- _dedent
- markdown
- .GMM
- _registry_entries
- flow_pylom.py
- BaseSets
- CODASets
- _resolve_update_value
- coda_log.py
- BaseReader
- _fake_sbatch
- flujo_svg
- FotR/__init__.py
- os
- _vtk_to_pylom_eltype
- .get_all_final_residuals
- _install_stub_modules
- marino2024_casos.py
- read_header
- ViewerHandle
- earendils_light.py
- _install_stub_modules
- test_sam_backpack_fixes.py
- fig1_geometry.py
- .fit
- test_sam_greengauss.py
- .save_to_h5
- fig2_sampling.py
- ._df_case_idx
- test_sam_hdf5reader.py
- test_sam_gmm.py
- ._parse_control_file
- types
- test_pylom_fixes.py
- flow_horses3d.py
- ._infer_geometric_g
- fuera_de_doc
- is_finished
- is_loaded
- _make_basic_dataset
- _tam_png

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 102 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 56 edges
6. `CellBlock` - 44 edges
7. `SAM` - 44 edges
8. `CODAResiduals` - 32 edges
9. `CODASets` - 31 edges
10. `_generate()` - 31 edges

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

## Communities (183 total, 103 thin omitted)

### Community 0 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.03
Nodes (30): CODASingleStats, gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently() (+22 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.08
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.08
Nodes (5): _Handler, MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.10
Nodes (3): main(), SAM, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.04
Nodes (27): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry() (+19 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 16 - "CellBlock"
Cohesion: 0.07
Nodes (3): Quality, Resolution, test_skin_friction()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (13): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+5 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.10
Nodes (27): read_control_keys(), _bc(), _cgns_node(), _cgns_str(), _face_rows(), _grid(), _inverse(), _need() (+19 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 24 - "LEGOLAS"
Cohesion: 0.09
Nodes (29): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, box_with_inner(), files(), _levels() (+21 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "numpy.py"
Cohesion: 0.12
Nodes (20): first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box(), test_sphere_first_node() (+12 more)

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
Cohesion: 0.12
Nodes (13): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), read_stats(), _record_bytes() (+5 more)

### Community 33 - "FRODO"
Cohesion: 0.07
Nodes (10): log(), run(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used(), test_mesh_map_keys_in_another_form_are_joined_by_value() (+2 more)

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.14
Nodes (10): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_and_update_classify_the_same_cases() (+2 more)

### Community 37 - "legolas/__init__.py"
Cohesion: 0.06
Nodes (22): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+14 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (5): Horses3DRing, _quoted(), test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 40 - "pytest"
Cohesion: 0.06
Nodes (55): solution_nodes(), box_mesh(), test_primitive_variables_free_stream(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1() (+47 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.24
Nodes (8): test_plot_absolute_mode_finds_the_unsuffixed_columns(), _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns(), _write_monitor()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.15
Nodes (33): _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks() (+25 more)

### Community 49 - "read_solution"
Cohesion: 0.17
Nodes (11): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+3 more)

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+13 more)

### Community 52 - "subprocess"
Cohesion: 0.14
Nodes (13): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+5 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_coda_plot_state.py"
Cohesion: 0.16
Nodes (10): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_plot_state_draws_every_case(), test_shape_tells_the_state_apart(), test_print_non_converged_in_the_1d_view() (+2 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "CellBlock"
Cohesion: 0.04
Nodes (30): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+22 more)

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "FotR/__init__.py"
Cohesion: 0.08
Nodes (4): BaseRing, __getattr__(), test_expand_nodelist(), test_job_name_pairs_and_fallback()

### Community 63 - "GANDALF"
Cohesion: 0.11
Nodes (3): GANDALF, test_facade_delegates_and_blocks_backpack(), test_gandalf_facade_needs_no_stages()

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (19): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+11 more)

### Community 70 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 72 - "test_legolas_convert.py"
Cohesion: 0.11
Nodes (18): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results() (+10 more)

### Community 74 - ".__init__"
Cohesion: 0.15
Nodes (4): _label_better(), _normalise_fields(), _normalise_node_fields(), _save_fields()

### Community 75 - "viewer.py"
Cohesion: 0.12
Nodes (4): _load_fields(), main(), _solution_info(), main()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.17
Nodes (16): read_header_info(), element_coords(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file() (+8 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+16 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.11
Nodes (9): _collect(), _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it() (+1 more)

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - ".generate_folders"
Cohesion: 0.10
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control() (+3 more)

### Community 88 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 91 - "_write_control"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 93 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "test_real_sphere"
Cohesion: 0.33
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 100 - "luminancia"
Cohesion: 0.25
Nodes (8): contraste(), divergente(), _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (22): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value() (+14 more)

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 117 - "CODASets"
Cohesion: 0.10
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 119 - "_resolve_update_value"
Cohesion: 0.14
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 120 - "coda_log.py"
Cohesion: 0.17
Nodes (4): find_logs(), _parse_date(), _py_signature(), test_find_logs_sorts_by_job_id()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 125 - "FotR/__init__.py"
Cohesion: 0.10
Nodes (8): juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__(), _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 132 - "marino2024_casos.py"
Cohesion: 0.31
Nodes (7): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), key()

### Community 133 - "read_header"
Cohesion: 0.17
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 139 - "fig1_geometry.py"
Cohesion: 0.29
Nodes (3): detail(), edge_contour(), write_loops()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 147 - "test_sam_hdf5reader.py"
Cohesion: 0.29
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 148 - "test_sam_gmm.py"
Cohesion: 0.47
Nodes (3): _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

## Knowledge Gaps
- **103 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `.get_all_final_residuals`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `CODASingleSets`, `test_sam_hdf5reader.py`, `test_sam_gmm.py`, `numpy.py`, `test_coda_single.py`, `Weapons`, `BaseSets`, `FRODO`, `Backpack`, `test_coda_plot_state.py`, `HDF5reader`, `FotR/__init__.py`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `CODAReader`, `EarendilsLight`, `BaseReader`, `BaseSets`, `CODASets`, `FotR/__init__.py`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `ARAGORN` connect `ARAGORN` to `FotR/__init__.py`, `aragorn.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `CaseRef` connect `CaseRef` to `._group`, `CODASingleSets`, `os`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._