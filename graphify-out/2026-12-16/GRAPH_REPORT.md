# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 128 files · ~293,155 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3192 nodes · 6909 edges · 173 communities (77 shown, 96 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 318 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8f9e1379`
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
- test_legolas_quality.py
- docs.yml
- test_numpy_reader.py
- topology.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- CODASingleSets
- test_legolas_io.py
- Convert
- Census
- aragorn.py
- LEGOLAS
- .extract_inputs
- test_legolas_resolution.py
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- viewer.py
- XFoilCase
- ViewerServer
- CellBlock
- Horses3DRing
- CODAStats
- json
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CaseRef
- Backpack
- test_rings_horses3d.py
- read_solution
- ndarray
- test_rings_gandalf.py
- subprocess
- legolas/generate_docs.py
- test_sam_gmm.py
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
- BaseStats
- .do_GET
- build_docs.py
- .create_final_tensor
- _select_model_worker
- test_coda_plot_state.py
- FilenamePattern
- Locate
- flow_numpy.py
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
- test_pylom_fixes.py
- ._save_result
- test_coda_residuals_plot.py
- make_solver_repo
- pytest
- CODASingleStats
- CODAReader
- EarendilsLight
- to_nodes
- luminancia
- Quality
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
- _centroids_from_conec
- Viewer
- NUMPYReader
- MonitorHandle
- _dedent
- markdown
- .GMM
- _registry_entries
- FotR/__init__.py
- is_loaded
- BaseReader
- BaseSets
- test_coda_residuals_consistency.py
- sets/horses3d.py
- flujo_svg
- _FakeDB
- os
- os
- .stage_difference_stats
- NUMPYFILEReader
- _vtk_to_pylom_eltype
- .get_all_final_residuals
- _install_stub_modules
- test_sam_gardener.py
- read_header
- ViewerHandle
- coda_log.py
- _install_stub_modules
- _fake_sbatch
- read_stats
- test_sam_backpack_fixes.py
- test_sam_greengauss.py
- gci_root
- .save_to_h5
- ._save_models
- test_fsp_report_and_load_campaign
- _StubReader
- types
- fuera_de_doc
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
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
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

## Communities (173 total, 96 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.11
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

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
Cohesion: 0.08
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.08
Nodes (5): _Handler, MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "test_legolas_quality.py"
Cohesion: 0.11
Nodes (17): gauss_lobatto(), _hex_jacobian(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron() (+9 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.14
Nodes (29): _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_define_subset_overwrite() (+21 more)

### Community 13 - "topology.py"
Cohesion: 0.07
Nodes (24): Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary(), section_faces() (+16 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (13): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+5 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (39): _newton_trilinear(), _angles(), worst_cells(), _bc(), _cgns_node(), _cgns_str(), _face_rows(), _grid() (+31 more)

### Community 20 - "Convert"
Cohesion: 0.13
Nodes (5): _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "Census"
Cohesion: 0.05
Nodes (14): read_control_bcs(), read_ini_bcs(), _strip(), Census, index(), _vec(), DictVisualizer, add() (+6 more)

### Community 24 - "LEGOLAS"
Cohesion: 0.07
Nodes (43): LEGOLAS, Boundary, box_mesh(), box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case() (+35 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (20): log(), run(), FRODO, db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars() (+12 more)

### Community 26 - "test_legolas_resolution.py"
Cohesion: 0.13
Nodes (16): _edges(), _arc(), _edge_lengths(), first_node_fraction(), _hex_directional(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction() (+8 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.10
Nodes (15): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+7 more)

### Community 29 - "build_marca.py"
Cohesion: 0.10
Nodes (23): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+15 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.14
Nodes (11): _field(), HorsesLayout, is_finished(), _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches() (+3 more)

### Community 33 - "viewer.py"
Cohesion: 0.11
Nodes (7): _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info()

### Community 37 - "CellBlock"
Cohesion: 0.04
Nodes (24): Convert, merge_points(), read(), _decode(), read(), _check_order(), read_actuator_points(), CellBlock (+16 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.12
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "json"
Cohesion: 0.09
Nodes (22): lagrange(), _finite_range(), read_control_keys(), solution_nodes(), _stats_variables(), write_stats_file(), test_lagrange_reproduces_polynomials_and_derivatives(), linear() (+14 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.16
Nodes (30): _generate(), _generate_sector(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+22 more)

### Community 49 - "read_solution"
Cohesion: 0.24
Nodes (12): read_solution(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only() (+4 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (22): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+14 more)

### Community 52 - "subprocess"
Cohesion: 0.11
Nodes (14): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+6 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_sam_gmm.py"
Cohesion: 0.47
Nodes (3): _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 57 - "CellBlock"
Cohesion: 0.07
Nodes (20): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+12 more)

### Community 59 - "siluetas.py"
Cohesion: 0.08
Nodes (26): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+18 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 63 - "GANDALF"
Cohesion: 0.06
Nodes (12): main(), case_dir(), generate(), root(), state(), submit(), halton(), member() (+4 more)

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (20): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+12 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.33
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.23
Nodes (11): element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_sensor_without_gradients(), test_surface_files_not_supported() (+3 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.06
Nodes (23): control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for(), read_header_info() (+15 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - ".generate_folders"
Cohesion: 0.09
Nodes (9): _block_key(), _control_keys(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control(), test_fsp_control() (+1 more)

### Community 91 - "test_coda_residuals_plot.py"
Cohesion: 0.26
Nodes (8): _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns(), _write_monitor()

### Community 92 - "make_solver_repo"
Cohesion: 0.29
Nodes (5): make_solver_repo(), repo(), sector(), src(), test_submit_cases_checks_the_repository()

### Community 93 - "pytest"
Cohesion: 0.09
Nodes (24): detect_format(), _hdf5_flavour(), read(), test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation() (+16 more)

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "to_nodes"
Cohesion: 0.20
Nodes (4): primitive_variables(), to_nodes(), test_primitive_variables_incompressible(), test_real_sphere()

### Community 100 - "luminancia"
Cohesion: 0.33
Nodes (6): _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (22): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value() (+14 more)

### Community 107 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "FotR/__init__.py"
Cohesion: 0.11
Nodes (7): log(), run(), juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__()

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.10
Nodes (15): case_ci_file(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only() (+7 more)

### Community 122 - "sets/horses3d.py"
Cohesion: 0.09
Nodes (5): cp_crit(), Horses3DSets, _slurm_cluster(), __getattr__(), xfoil_parser()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 124 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 125 - "os"
Cohesion: 0.05
Nodes (10): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _defined_zones(), _referenced_zones(), _strip_comment(), __getattr__() (+2 more)

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 132 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 133 - "read_header"
Cohesion: 0.17
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 136 - "coda_log.py"
Cohesion: 0.17
Nodes (4): find_logs(), _parse_date(), _py_signature(), test_find_logs_sorts_by_job_id()

### Community 139 - "_fake_sbatch"
Cohesion: 0.22
Nodes (6): _fake_sbatch(), test_submit_cases_chain_after_a_finished_or_failed_order(), test_submit_cases_chains_the_orders(), test_submit_cases_runs_run_sh(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 140 - "read_stats"
Cohesion: 0.29
Nodes (5): IncompleteFileError, read_stats(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files()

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

## Knowledge Gaps
- **96 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `NUMPYFILEReader`, `Horses3DReader`, `.get_all_final_residuals`, `CODASets`, `test_sam_gardener.py`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `CODASingleSets`, `test_legolas_io.py`, `Census`, `.extract_inputs`, `Weapons`, `BaseSets`, `Backpack`, `test_sam_gmm.py`, `HDF5reader`, `DifferentialOperators`, `.create_final_tensor`, `pytest`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `FotR/__init__.py`, `BaseSets`, `test_coda_residuals_consistency.py`, `os`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.11462450592885376 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `.extract_inputs` to `EarendilsLight`, `BaseStats`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `flow_coda.py`, `os`, `CODASingleReader`, `flow_numpy.py`, `_centroids_from_conec`, `.copy`, `FotR/__init__.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `test_pylom_fixes.py`, `.__init__`, `test_coda_single.py`, `.__getattr__`, `GANDALF`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._