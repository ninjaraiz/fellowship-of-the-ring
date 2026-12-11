# Graph Report - fellowship-of-the-ring  (2026-12-11)

## Corpus Check
- 117 files · ~239,052 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 257 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2989 nodes · 6524 edges · 162 communities (74 shown, 88 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 305 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `03775395`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- write_horses_file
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
- CellBlock
- test_coda_subsets.py
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- PYLOMReader
- .stage_difference_stats_variable
- .extract_inputs
- test_horses2plt.py
- residuals/coda.py
- test_coda_single.py
- numpy.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- test_coda_residuals_consistency.py
- Quality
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
- read_header
- ndarray
- CODASingleReader
- MonitorHandle
- legolas/generate_docs.py
- .get_all_final_residuals
- ClusterPlotter
- .prepare
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- rings/horses3d.py
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- quality.py
- viewer.py
- .create_final_tensor
- pandas
- _select_model_worker
- _centroids_from_conec
- FilenamePattern
- viewer.py
- ._save_figures
- GIMLI
- server
- frodo_sam/generate_docs.py
- _install_stub_modules
- _Shortcut
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- rings/horses3d.py
- CODAReader
- .restart_stalled_cases
- ._save_result
- numpy.py
- make_solver_repo
- aragorn.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- test_horses3d_hsol.py
- marino2024_casos.py
- Viewer
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- coda_monitor.py
- _vtk_to_pylom_eltype
- .surface_derivative
- flow_pylom.py
- _dedent
- .GMM
- _registry_entries
- test_fsp_report_and_load_campaign
- _FakeDB
- register_model
- _stage_label
- census.py
- test_sam_backpack_fixes.py
- os
- test_sam_greengauss.py
- marino2024_casos.py
- to_nodes
- ViewerHandle
- test_sam_hdf5reader.py
- gci_root
- test_extract_inputs_is_atomic_per_case
- _fake_sbatch
- test_sam_gardener.py
- test_sam_gmm.py
- .save_to_h5
- .load
- types
- flow_horses3d.py
- flow_numpy.py
- test_richardson_recovers_a_known_order
- reader
- test_sets_imports_without_pylom
- test_case_ref_rereads_when_nothing_is_materialised
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios
- box_mesh

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 101 edges
2. `FRODO` - 84 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `SAM` - 43 edges
8. `CODAResiduals` - 39 edges
9. `CODASets` - 31 edges
10. `_generate()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `main()` --calls--> `GANDALF`  [EXTRACTED]
  examples/gci_codasingle.py → FotR/characters/gandalf.py
- `generate()` --calls--> `GANDALF`  [EXTRACTED]
  examples/horses3d/marino2024_casos.py → FotR/characters/gandalf.py
- `submit()` --calls--> `GANDALF`  [EXTRACTED]
  examples/horses3d/marino2024_casos.py → FotR/characters/gandalf.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (162 total, 88 thin omitted)

### Community 0 - "write_horses_file"
Cohesion: 0.25
Nodes (11): read_solution(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_selection_reads_requested_elements_in_order(), test_sensor_without_gradients() (+3 more)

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

### Community 7 - "pandas"
Cohesion: 0.07
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "_vtk_to_pylom_eltype"
Cohesion: 0.10
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "CellBlock"
Cohesion: 0.04
Nodes (25): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), _hex_edges() (+17 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (15): CodaCase, find_logs(), key(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id() (+7 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (26): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+18 more)

### Community 19 - "numpy.py"
Cohesion: 0.08
Nodes (32): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), _bc(), _cgns_node(), _cgns_str() (+24 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 24 - ".stage_difference_stats_variable"
Cohesion: 0.06
Nodes (41): LEGOLAS, _decode(), read(), Boundary, CellBlock, hex_face_grid(), box_with_inner(), files() (+33 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (18): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+10 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "residuals/coda.py"
Cohesion: 0.09
Nodes (15): _case_ci_file(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+7 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.12
Nodes (12): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+4 more)

### Community 29 - "numpy.py"
Cohesion: 0.07
Nodes (48): gauss_lobatto(), first_node_fraction(), test_primitive_variables_free_stream(), test_linear_kinds_are_oriented_for_vtk(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order() (+40 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.10
Nodes (15): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), mesh_name_orders(), read_mesh(), _read_records() (+7 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (8): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_mesh_map_keys_in_another_form_are_joined_by_value(), test_parse_joins_by_folder_and_records_mesh(), test_residuals_reuse_coda_class(), test_unfinished_case_is_extracted_from_the_stages_it_has(), pylom_file(), test_round_trip_keeps_case_level_variables()

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.14
Nodes (11): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases(), test_print_non_converged_in_the_1d_view() (+3 more)

### Community 37 - "Quality"
Cohesion: 0.06
Nodes (10): _angles(), _edges(), Quality, worst_cells(), _arc(), _edge_lengths(), _hex_directional(), _label_better() (+2 more)

### Community 39 - "Resolution"
Cohesion: 0.05
Nodes (24): _newton_hex(), _newton_trilinear(), read_actuator_points(), _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners(), quad_corners() (+16 more)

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

### Community 49 - "read_header"
Cohesion: 0.19
Nodes (10): find_solutions(), read_header(), element_coords(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_not_a_horses_file() (+2 more)

### Community 51 - "CODASingleReader"
Cohesion: 0.13
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 57 - "cgns.py"
Cohesion: 0.10
Nodes (17): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+9 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "rings/horses3d.py"
Cohesion: 0.05
Nodes (8): main(), symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), __getattr__()

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 68 - "viewer.py"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 70 - "pandas"
Cohesion: 0.07
Nodes (3): BaseReader, NUMPYFILEReader, BaseStats

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "viewer.py"
Cohesion: 0.23
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "CODASets"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.13
Nodes (10): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control() (+2 more)

### Community 89 - ".restart_stalled_cases"
Cohesion: 0.20
Nodes (3): _output_stage(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "test_horses3d_hsol.py"
Cohesion: 0.25
Nodes (6): gl_nodes(), _stats_arrays(), test_import_needs_numpy_only(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 109 - ".surface_derivative"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 117 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 123 - "census.py"
Cohesion: 0.21
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 125 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 127 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 129 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 133 - "to_nodes"
Cohesion: 0.29
Nodes (3): to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_to_nodes_local_order()

### Community 135 - "test_sam_hdf5reader.py"
Cohesion: 0.29
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 137 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 139 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 140 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 141 - "test_sam_gmm.py"
Cohesion: 0.47
Nodes (3): _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 143 - ".load"
Cohesion: 0.25
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 161 - "box_mesh"
Cohesion: 0.07
Nodes (30): face_geometry(), origin(), solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes() (+22 more)

## Knowledge Gaps
- **88 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `pandas` to `Horses3DReader`, `test_sam_hdf5reader.py`, `_vtk_to_pylom_eltype`, `test_sam_gardener.py`, `test_sam_gmm.py`, `CODASingleSets`, `residuals/coda.py`, `numpy.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `Backpack`, `CODAResiduals`, `CODASingleReader`, `HDF5reader`, `rings/horses3d.py`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `pandas`, `CODAReader`, `EarendilsLight`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`?**
  _High betweenness centrality (0.152) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `marino2024_casos.py`, `EarendilsLight`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `flow_coda.py`, `pandas`, `pandas`, `_centroids_from_conec`, `flow_pylom.py`, `flow_horses3d.py`, `flow_numpy.py`, `CODASingleReader`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `.extract_inputs`, `residuals/coda.py`, `test_coda_single.py`, `rings/horses3d.py`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `pandas`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._