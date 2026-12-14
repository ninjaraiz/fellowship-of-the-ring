# Graph Report - fellowship-of-the-ring  (2026-12-14)

## Corpus Check
- 127 files · ~284,314 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 66 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)

## Summary
- 3172 nodes · 6908 edges · 178 communities (83 shown, 95 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 308 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7ce1bf98`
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
- json
- test_numpy_reader.py
- Mesh
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- GANDALF
- numpy.py
- Convert
- CaseRef
- test_horses3d.py
- NUMPYFILEReader
- LEGOLAS
- .extract_inputs
- test_horses2plt.py
- re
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
- .stage_difference_stats_variable
- test_legolas_solution.py
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- test_horses3d_hsol.py
- ndarray
- test_rings_gandalf.py
- viewer.py
- legolas/generate_docs.py
- test_coda_plot_state.py
- ClusterPlotter
- gimli.py
- cgns.py
- Solution
- siluetas.py
- HDF5reader
- BaseClusterModel
- rings/horses3d.py
- pytest
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- Locate
- build_docs.py
- .create_final_tensor
- test_save_to_npy.py
- _select_model_worker
- _centroids_from_conec
- FilenamePattern
- main
- Quality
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
- .get_all_final_residuals
- ._save_result
- _Handler
- make_solver_repo
- .extract_inputs
- aragorn.py
- marino2024_casos.py
- EarendilsLight
- marino2024_casos.py
- .do_GET
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODAReader
- build_gci_report.py
- PYLOMReader
- MonitorHandle
- legolas/generate_docs.py
- fig1_geometry.py
- .GMM
- _registry_entries
- test_fsp_report_and_load_campaign
- BaseSets
- CODASets
- _select_model_worker
- ._normalise_cases_idx
- flujo_svg
- read
- os
- BaseResiduals
- _vtk_to_pylom_eltype
- .richardson
- read_header
- ViewerHandle
- _cases
- .load
- _install_stub_modules
- test_sam_backpack_fixes.py
- FotR/__init__.py
- gci_root
- ._monitor_folders
- test_sam_greengauss.py
- ._df_case_idx
- test_coda_wall_integrals.py
- sys
- ._parse_control_file
- ._job_name
- types
- test_pylom_fixes.py
- ._infer_geometric_g
- _tam_png
- test_richardson_recovers_a_known_order
- is_loaded
- _read_dat
- test_sets_imports_without_pylom
- test_case_ref_rereads_when_nothing_is_materialised
- _registry_entries
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 93 edges
2. `FRODO` - 84 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 66 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `SAM` - 41 edges
8. `CODAResiduals` - 38 edges
9. `_generate()` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `generate()` --calls--> `GANDALF`  [EXTRACTED]
  examples/horses3d/marino2024_casos.py → FotR/characters/gandalf.py
- `submit()` --calls--> `GANDALF`  [EXTRACTED]
  examples/horses3d/marino2024_casos.py → FotR/characters/gandalf.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (178 total, 95 thin omitted)

### Community 0 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.10
Nodes (21): Horses3DReader, test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_define_and_resolve_subset(), test_df_state_has_list_valued_p_available_not_fixed_columns() (+13 more)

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
Cohesion: 0.09
Nodes (21): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo() (+13 more)

### Community 6 - "MonitorServer"
Cohesion: 0.10
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.10
Nodes (3): SAM, lazy_module(), mesh_name_orders()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "json"
Cohesion: 0.07
Nodes (25): cell_info(), face_geometry(), _hex_edges(), origin(), _row_boundary(), _tris_per_face(), zone_faces(), zone_list() (+17 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.05
Nodes (20): Census, _vec(), merge_points(), read(), Mesh, _corner_range(), section_faces(), all_faces() (+12 more)

### Community 14 - "pytest"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (14): CodaCase, find_logs(), make_case(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit(), test_live_rate_and_eta() (+6 more)

### Community 18 - "GANDALF"
Cohesion: 0.09
Nodes (4): main(), GANDALF, test_facade_delegates_and_blocks_backpack(), test_gandalf_facade_needs_no_stages()

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (34): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+26 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_horses3d.py"
Cohesion: 0.19
Nodes (20): basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_extract_outputs_refuses_unfinished_solutions(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none() (+12 more)

### Community 24 - "LEGOLAS"
Cohesion: 0.07
Nodes (44): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, hex_face_grid(), first_node_fraction(), box_mesh() (+36 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.08
Nodes (15): control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for(), read_header_info() (+7 more)

### Community 27 - "re"
Cohesion: 0.10
Nodes (11): _current_slurm_cluster(), _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs(), _slurm_node_cpus(), test_patch_line_ignores_indented_lines() (+3 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.08
Nodes (13): CODASingleReader, gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_extract_inputs_is_atomic_per_case(), test_parse_joins_by_folder_and_records_mesh() (+5 more)

### Community 29 - "build_marca.py"
Cohesion: 0.09
Nodes (28): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+20 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.13
Nodes (11): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches() (+3 more)

### Community 33 - "FRODO"
Cohesion: 0.07
Nodes (9): read_db(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used(), test_mesh_map_keys_in_another_form_are_joined_by_value(), test_unfinished_case_is_extracted_from_the_stages_it_has() (+1 more)

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.12
Nodes (13): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+5 more)

### Community 37 - "legolas/__init__.py"
Cohesion: 0.06
Nodes (29): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), _hex_jacobian(), lagrange(), _linear_jacobian() (+21 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.11
Nodes (5): Horses3DRing, is_finished(), test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "test_legolas_solution.py"
Cohesion: 0.13
Nodes (18): solution_nodes(), write_stats_file(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_series_lists_complete_autosaves_of_one_order() (+10 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.13
Nodes (10): CODAResiduals, _stage_label(), _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes() (+2 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.14
Nodes (31): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), src(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls() (+23 more)

### Community 49 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (13): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+5 more)

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.18
Nodes (17): _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign(), test_compute_param_formula_and_rejection(), test_compute_param_requires_define_first() (+9 more)

### Community 52 - "viewer.py"
Cohesion: 0.09
Nodes (8): _label_better(), launch(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _parse_date(), _py_signature(), launch()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.13
Nodes (10): _arg(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _google_split(), _methods(), _signature() (+2 more)

### Community 54 - "test_coda_plot_state.py"
Cohesion: 0.29
Nodes (7): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_plot_state_draws_every_case(), test_shape_tells_the_state_apart()

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "cgns.py"
Cohesion: 0.06
Nodes (25): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+17 more)

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "rings/horses3d.py"
Cohesion: 0.06
Nodes (8): _sbatch(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _referenced_zones(), __getattr__(), _slurm_cluster()

### Community 63 - "pytest"
Cohesion: 0.07
Nodes (35): CellBlock, gauss_lobatto(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_vtk_tables_match_vtk() (+27 more)

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (21): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+13 more)

### Community 70 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.12
Nodes (14): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+6 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.19
Nodes (14): element_coords(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_header_name_padded_with_spaces(), test_import_needs_numpy_only(), test_incomplete_file() (+6 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.11
Nodes (9): _collect(), _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it() (+1 more)

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - ".generate_folders"
Cohesion: 0.08
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control() (+3 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), test_submit_cases_checks_the_repository()

### Community 94 - "aragorn.py"
Cohesion: 0.11
Nodes (4): halton(), member(), __getattr__(), xfoil_parser()

### Community 95 - "marino2024_casos.py"
Cohesion: 0.33
Nodes (7): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), key()

### Community 97 - "EarendilsLight"
Cohesion: 0.12
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.14
Nodes (24): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+16 more)

### Community 108 - "build_gci_report.py"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 111 - "legolas/generate_docs.py"
Cohesion: 0.17
Nodes (11): _class_cards(), _dedent(), _formats(), _function_card(), _imports(), main(), _module_of(), _nested_aliases() (+3 more)

### Community 112 - "fig1_geometry.py"
Cohesion: 0.29
Nodes (3): detail(), edge_contour(), write_loops()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 116 - "BaseSets"
Cohesion: 0.08
Nodes (3): BaseSets, Horses3DSets, NUMPYFILESets

### Community 117 - "CODASets"
Cohesion: 0.11
Nodes (5): CODASets, _compressed(), test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable()

### Community 122 - "._normalise_cases_idx"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 133 - "read_header"
Cohesion: 0.17
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 135 - "_cases"
Cohesion: 0.47
Nodes (5): CODASingleRing, _cases(), test_single_duplicate_basenames_rejected(), test_single_mesh_validation(), test_single_per_case_mesh_and_map()

### Community 136 - ".load"
Cohesion: 0.20
Nodes (6): primitive_variables(), read_stats(), _selection(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 139 - "FotR/__init__.py"
Cohesion: 0.13
Nodes (6): juntar_db(), read_db_CODA(), __getattr__(), _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 140 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 141 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 144 - "test_coda_wall_integrals.py"
Cohesion: 0.16
Nodes (8): db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall(), _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 146 - "sys"
Cohesion: 0.15
Nodes (7): log(), run(), log(), run(), log(), run(), symlog()

### Community 167 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

## Knowledge Gaps
- **95 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `test_sam_backpack_fixes.py`, `FotR/__init__.py`, `test_sam_greengauss.py`, `test_coda_wall_integrals.py`, `sys`, `CaseRef`, `NUMPYFILEReader`, `re`, `test_coda_single.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `legolas/__init__.py`, `Backpack`, `HDF5reader`, `rings/horses3d.py`, `pytest`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `EarendilsLight`, `BaseSets`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.0953058321479374 - nodes in this community are weakly interconnected._
- **Why does `ARAGORN` connect `ARAGORN` to `FotR/__init__.py`, `aragorn.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Horses3DReader` (e.g. with `SAM` and `test_geometric_g_from_name()`) actually correct?**
  _`Horses3DReader` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `EarendilsLight`, `test_pylom_fixes.py`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `flow_coda.py`, `os`, `_centroids_from_conec`, `FotR/__init__.py`, `sys`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `.extract_inputs`, `re`, `test_coda_single.py`, `marino2024_casos.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._