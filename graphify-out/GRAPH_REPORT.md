# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 128 files · ~297,905 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3215 nodes · 6954 edges · 200 communities (78 shown, 122 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 309 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3c7875dc`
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
- PYLOMReader
- LEGOLAS
- .extract_inputs
- pytest
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- ViewerServer
- XFoilCase
- test_horses3d.py
- viewer.py
- Horses3DRing
- CODAStats
- numpy.py
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- Backpack
- test_rings_horses3d.py
- to_nodes
- ndarray
- test_rings_gandalf.py
- subprocess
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
- BaseResiduals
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
- Quality
- BaseReader
- CODASingleStats
- fig2_sampling.py
- CODAReader
- EarendilsLight
- write_stats_file
- launch
- ._group
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
- _FakeDB
- Viewer
- NUMPYReader
- MonitorHandle
- _dedent
- _centroids_from_conec
- .GMM
- _registry_entries
- FotR/__init__.py
- coda_log.py
- BaseReader
- .fit
- BaseSets
- test_coda_residuals_consistency.py
- FRODO
- sets/horses3d.py
- flujo_svg
- .load
- BaseRing
- os
- .stage_difference_stats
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
- _define_blocks
- test_sam_greengauss.py
- gci_root
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios
- HorsesLayout
- test_fsp_report_and_load_campaign
- types
- _vtk_to_pylom_eltype
- fuera_de_doc
- _install_stub_modules
- _Handler
- _cases
- read_header
- ._parse_control_file
- ._job_name
- .save_to_h5
- sys
- test_sam_gmm.py
- ._infer_geometric_g
- is_finished
- _make_basic_dataset
- dataset_TIFON_merge.py
- _StubReader
- is_loaded
- _collect

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 95 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 66 edges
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

## Communities (200 total, 122 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.14
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 1 - "Horses3DReader"
Cohesion: 0.12
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.08
Nodes (16): test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_normalises_over_the_whole_tensor(), test_reduce_cases_accepts_a_callable(), test_reduce_cases_builds_one_row_per_case() (+8 more)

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
Nodes (3): main(), SAM, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "box_mesh"
Cohesion: 0.07
Nodes (40): face_geometry(), origin(), zone_faces(), solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables() (+32 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.14
Nodes (29): _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_define_subset_overwrite() (+21 more)

### Community 13 - "topology.py"
Cohesion: 0.04
Nodes (23): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), _hex_edges() (+15 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (15): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+7 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.08
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 24 - "LEGOLAS"
Cohesion: 0.07
Nodes (34): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, _decode(), read(), Boundary, CellBlock (+26 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "pytest"
Cohesion: 0.06
Nodes (39): gauss_lobatto(), lagrange(), test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube() (+31 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.12
Nodes (12): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+4 more)

### Community 29 - "build_marca.py"
Cohesion: 0.09
Nodes (29): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+21 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.15
Nodes (11): _field(), IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), read_stats(), _record_bytes(), _sample_matches() (+3 more)

### Community 35 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 37 - "viewer.py"
Cohesion: 0.12
Nodes (6): _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _solution_info()

### Community 38 - "Horses3DRing"
Cohesion: 0.10
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "numpy.py"
Cohesion: 0.04
Nodes (41): edge_contour(), _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), _hex_jacobian(), _linear_jacobian() (+33 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.11
Nodes (38): _fake_sbatch(), _generate(), _keys(), make_mesh(), make_solver_repo(), repo(), _ring(), sector() (+30 more)

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.18
Nodes (17): _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign(), test_compute_param_formula_and_rejection(), test_compute_param_requires_define_first() (+9 more)

### Community 52 - "subprocess"
Cohesion: 0.13
Nodes (13): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+5 more)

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
Cohesion: 0.05
Nodes (28): detail(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name() (+20 more)

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (21): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+13 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.33
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 75 - "marino2024_casos.py"
Cohesion: 0.33
Nodes (7): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), key()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.18
Nodes (21): read_solution(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+13 more)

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
Cohesion: 0.09
Nodes (12): _block_key(), _block_values(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info() (+4 more)

### Community 91 - "test_coda_residuals_plot.py"
Cohesion: 0.21
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 97 - "EarendilsLight"
Cohesion: 0.11
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "write_stats_file"
Cohesion: 0.29
Nodes (5): append_extension(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 100 - "launch"
Cohesion: 0.20
Nodes (3): launch(), Viewer, test_launch_reports_a_failing_server()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 107 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 110 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "FotR/__init__.py"
Cohesion: 0.14
Nodes (5): symlog(), __getattr__(), _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 119 - "BaseSets"
Cohesion: 0.07
Nodes (3): BaseSets, CODASingleSets, NUMPYFILESets

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.11
Nodes (14): case_ci_file(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns() (+6 more)

### Community 121 - "FRODO"
Cohesion: 0.09
Nodes (7): read_db(), FRODO, test_df_state_is_ordered_by_case_idx(), test_mesh_map_keys_in_another_form_are_joined_by_value(), test_parse_joins_by_folder_and_records_mesh(), test_residuals_reuse_coda_class(), test_unjoinable_folder_does_not_break_final_residuals()

### Community 122 - "sets/horses3d.py"
Cohesion: 0.10
Nodes (4): cp_crit(), _save_fields(), __getattr__(), xfoil_parser()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 124 - ".load"
Cohesion: 0.25
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 125 - "BaseRing"
Cohesion: 0.07
Nodes (5): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 132 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 141 - "_define_blocks"
Cohesion: 0.29
Nodes (7): _define_blocks(), _generate_sector(), test_fsp_keep_errors_before_writing(), test_fsp_keeps_periodic_pair_coupled_bcs_and_their_monitors(), test_fsp_warns_when_the_mass_flow_controller_may_act(), test_fsp_without_keep_zones_is_all_inflow(), test_monitor_numbers_with_a_gap_are_an_error()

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

### Community 177 - "read_header"
Cohesion: 0.20
Nodes (7): _find_extension(), find_solutions(), read_extension(), read_header(), test_find_solutions(), test_not_a_horses_file(), test_real_adp_fsp_with_mass_flow_statistics()

### Community 182 - "sys"
Cohesion: 0.18
Nodes (6): log(), run(), log(), run(), log(), run()

### Community 183 - "test_sam_gmm.py"
Cohesion: 0.47
Nodes (3): _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

## Knowledge Gaps
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `CODASets`, `Horses3DReader`, `test_sam_greengauss.py`, `DictVisualizer`, `pytest`, `Weapons`, `BaseSets`, `numpy.py`, `Backpack`, `test_sam_gmm.py`, `HDF5reader`, `DifferentialOperators`, `.create_final_tensor`, `test_coda_residuals_plot.py`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `FotR/__init__.py`, `BaseReader`, `BaseSets`, `test_coda_residuals_consistency.py`, `FRODO`, `BaseRing`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._
- **Why does `EarendilsLight` connect `EarendilsLight` to `os`, `GANDALF`, `earendils_light.py`, `_Fake`, `_Shortcut`, `FotR/__init__.py`, `test_earendils_light.py`, `FRODO`, `BaseRing`, `GANDALF`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Horses3DReader` (e.g. with `SAM` and `test_geometric_g_from_name()`) actually correct?**
  _`Horses3DReader` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `test_horses3d.py`, `is_finished`, `os`, `test_rings_horses3d.py`, `._parse_control_file`, `test_horses2plt.py`, `.extract_inputs`, `_write_control`, `._infer_geometric_g`, `._discover_related_result_files`, `BaseReader`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._