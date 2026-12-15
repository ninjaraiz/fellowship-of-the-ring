# Graph Report - fellowship-of-the-ring  (2026-12-15)

## Corpus Check
- 128 files · ~290,515 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3199 nodes · 6966 edges · 164 communities (82 shown, 82 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 324 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `258e950c`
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
- test_sam_hdf5reader.py
- docs.yml
- test_numpy_reader.py
- Mesh
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- CODASingleSets
- numpy.py
- Convert
- CaseRef
- .restart_stalled_cases
- BaseReader
- LEGOLAS
- .extract_inputs
- numpy.py
- _restart_script_text
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- test_coda_residuals_consistency.py
- test_legolas_solution.py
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
- to_nodes
- ndarray
- test_rings_gandalf.py
- argparse
- legolas/generate_docs.py
- test_coda_plot_state.py
- ClusterPlotter
- .prepare
- cgns.py
- Solution
- siluetas.py
- HDF5reader
- BaseClusterModel
- FotR/__init__.py
- GANDALF
- LazyRegistry
- DifferentialOperators
- Census
- Locate
- build_docs.py
- .create_final_tensor
- test_save_to_npy.py
- _select_model_worker
- _centroids_from_conec
- FilenamePattern
- os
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
- test_horses3d.py
- _write_control
- ._save_result
- _Handler
- make_solver_repo
- BaseResiduals
- solver_tools/__init__.py
- CODAReader
- EarendilsLight
- .extract_inputs
- marino2024_casos.py
- .do_GET
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- test_legolas_locate.py
- CODASingleReader
- Viewer
- NUMPYFILEReader
- MonitorHandle
- _dedent
- .__init__
- .GMM
- _registry_entries
- CODASets
- _resolve_update_value
- fig2_sampling.py
- ._parse_control_file
- _fake_sbatch
- flujo_svg
- ._job_name
- test_sam_gardener.py
- os
- _vtk_to_pylom_eltype
- ._save_models
- .richardson
- read_header
- ViewerHandle
- _stage_label
- read_stats
- _install_stub_modules
- test_sam_backpack_fixes.py
- FotR/__init__.py
- gci_root
- test_sam_greengauss.py
- .save_to_h5
- test_import_needs_numpy_only
- flow_numpy.py
- types
- _StubReader
- ._infer_geometric_g
- is_finished
- _make_basic_dataset
- test_pylom_fixes.py
- _set_sbatch_option
- _script_from_sh
- _tam_png
- fuera_de_doc
- _collect
- is_loaded
- test_import_needs_the_standard_library_only
- ._normalise_cases_idx

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 101 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `SAM` - 44 edges
8. `CODAResiduals` - 39 edges
9. `CODASets` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
- `read_db_CODA()` --calls--> `FRODO`  [EXTRACTED]
  examples/dataset_TIFON_merge.py → FotR/characters/frodo.py
- `state()` --calls--> `FRODO`  [EXTRACTED]
  examples/horses3d/marino2024_casos.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (164 total, 82 thin omitted)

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
Cohesion: 0.05
Nodes (25): test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_drops_variables_missing_in_some_case() (+17 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (7): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.07
Nodes (6): _current_slurm_cluster(), SAM, BaseSets, NUMPYFILESets, BaseStats, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "test_sam_hdf5reader.py"
Cohesion: 0.29
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.05
Nodes (28): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+20 more)

### Community 14 - "pytest"
Cohesion: 0.08
Nodes (9): reader(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises() (+1 more)

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (5): CodaLog, _finite(), test_a_file_that_shrinks_is_read_again(), test_incremental_reads_match_a_full_read(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (8): CodaCase, find_logs(), _read_dat(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_live_rate_and_eta(), test_real_log_agrees_with_the_monitors_coda_writes(), test_summary_reads_run_sh_and_is_json_safe()

### Community 19 - "numpy.py"
Cohesion: 0.05
Nodes (40): _check_order(), detect_format(), _hdf5_flavour(), read(), _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners() (+32 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - ".restart_stalled_cases"
Cohesion: 0.20
Nodes (3): _output_stage(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 23 - "BaseReader"
Cohesion: 0.06
Nodes (4): cp_crit(), BaseReader, PYLOMReader, test_parse_requires_df_cases()

### Community 24 - "LEGOLAS"
Cohesion: 0.10
Nodes (24): LEGOLAS, Boundary, hex_face_grid(), box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case() (+16 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "numpy.py"
Cohesion: 0.09
Nodes (23): _decode(), read(), first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed(), test_report_and_fields() (+15 more)

### Community 27 - "_restart_script_text"
Cohesion: 0.33
Nodes (4): _patch_line(), _restart_script_text(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name()

### Community 28 - "test_coda_single.py"
Cohesion: 0.09
Nodes (16): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+8 more)

### Community 29 - "build_marca.py"
Cohesion: 0.08
Nodes (29): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+21 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.12
Nodes (11): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), mesh_name_orders(), read_mesh(), _read_records(), _record_bytes() (+3 more)

### Community 33 - "FRODO"
Cohesion: 0.09
Nodes (7): log(), run(), log(), run(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_extract_inputs_is_atomic_per_case()

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.09
Nodes (15): case_ci_file(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only() (+7 more)

### Community 37 - "test_legolas_solution.py"
Cohesion: 0.06
Nodes (31): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian(), worst_cells() (+23 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.08
Nodes (4): Horses3DRing, test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 40 - "pytest"
Cohesion: 0.06
Nodes (48): CellBlock, box_mesh(), test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube() (+40 more)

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
Cohesion: 0.16
Nodes (32): _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks() (+24 more)

### Community 49 - "to_nodes"
Cohesion: 0.20
Nodes (6): primitive_variables(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (22): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+14 more)

### Community 52 - "argparse"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_coda_plot_state.py"
Cohesion: 0.33
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 57 - "cgns.py"
Cohesion: 0.08
Nodes (20): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+12 more)

### Community 59 - "siluetas.py"
Cohesion: 0.08
Nodes (26): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+18 more)

### Community 62 - "FotR/__init__.py"
Cohesion: 0.10
Nodes (4): BaseRing, CODARing, _replace_mesh_placeholder(), __getattr__()

### Community 63 - "GANDALF"
Cohesion: 0.10
Nodes (9): case_dir(), generate(), root(), state(), submit(), GANDALF, key(), test_facade_delegates_and_blocks_backpack() (+1 more)

### Community 66 - "Census"
Cohesion: 0.05
Nodes (14): read_control_bcs(), read_ini_bcs(), _strip(), Census, index(), _vec(), DictVisualizer, add() (+6 more)

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (21): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+13 more)

### Community 70 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "os"
Cohesion: 0.06
Nodes (13): main(), launch(), _load_fields(), main(), _save_fields(), _solution_info(), _sbatch(), _slurm_active_workdirs() (+5 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (20): read_solution(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+12 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - ".generate_folders"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 88 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 89 - "_write_control"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (28): _criteria(), _get(), log_text(), make_case(), read_log(), server(), stage_text(), _status() (+20 more)

### Community 105 - "test_legolas_locate.py"
Cohesion: 0.15
Nodes (9): _newton_trilinear(), read_actuator_points(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra(), test_read_actuator_points() (+1 more)

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - ".__init__"
Cohesion: 0.18
Nodes (3): _label_better(), _normalise_fields(), _normalise_node_fields()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 117 - "CODASets"
Cohesion: 0.11
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 122 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 125 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 133 - "read_header"
Cohesion: 0.15
Nodes (6): find_solutions(), HorsesHeader, read_header(), test_find_solutions(), test_header_fields(), test_not_a_horses_file()

### Community 136 - "read_stats"
Cohesion: 0.32
Nodes (6): read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 139 - "FotR/__init__.py"
Cohesion: 0.13
Nodes (5): juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__()

### Community 140 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 147 - "types"
Cohesion: 0.27
Nodes (4): _db(), _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 170 - "._normalise_cases_idx"
Cohesion: 0.16
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

## Knowledge Gaps
- **82 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `test_sam_backpack_fixes.py`, `FotR/__init__.py`, `test_sam_hdf5reader.py`, `test_sam_greengauss.py`, `CODASingleSets`, `types`, `BaseReader`, `numpy.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `Backpack`, `CODAResiduals`, `HDF5reader`, `FotR/__init__.py`, `DifferentialOperators`, `Census`, `.create_final_tensor`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `NUMPYFILEReader`, `CODASets`, `test_sam_gardener.py`?**
  _High betweenness centrality (0.124) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1225296442687747 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `EarendilsLight`, `test_pylom_fixes.py`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `flow_coda.py`, `os`, `_centroids_from_conec`, `FotR/__init__.py`, `flow_numpy.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `.extract_inputs`, `test_coda_single.py`, `GANDALF`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._