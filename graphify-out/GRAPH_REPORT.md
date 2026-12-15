# Graph Report - fellowship-of-the-ring  (2026-12-15)

## Corpus Check
- 128 files · ~290,515 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3184 nodes · 6887 edges · 175 communities (78 shown, 97 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 318 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `db898f8c`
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
- numpy.py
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
- viewer.py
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
- pack
- ._save_result
- _Handler
- make_solver_repo
- BaseResiduals
- aragorn.py
- CODAReader
- EarendilsLight
- .load
- luminancia
- .do_GET
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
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
- _FakeReader
- test_fsp_report_and_load_campaign
- _fake_sbatch
- flujo_svg
- test_sam_gardener.py
- os
- test_extract_inputs_is_atomic_per_case
- _vtk_to_pylom_eltype
- .get_all_final_residuals
- ._save_models
- .richardson
- read_header
- ViewerHandle
- test_richardson_recovers_a_known_order
- _install_stub_modules
- test_sam_backpack_fixes.py
- test_sets_imports_without_pylom
- gci_root
- test_sam_greengauss.py
- test_case_ref_rereads_when_nothing_is_materialised
- .save_to_h5
- test_compute_var_broadcasts_a_scalar_expression
- flow_numpy.py
- test_create_jset_drops_variables_missing_in_some_case
- _StubReader
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios
- fuera_de_doc
- _collect
- is_loaded
- ._normalise_cases_idx

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 101 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `SAM` - 44 edges
8. `CODAResiduals` - 32 edges
9. `CODASets` - 31 edges
10. `_ring()` - 31 edges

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

## Communities (175 total, 97 thin omitted)

### Community 0 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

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
Cohesion: 0.09
Nodes (17): _assert_skipped_untouched(), case(), _FakeDB, _forbid_slurm(), _make_case(), on_flexo(), _snapshot(), test_dry_run_changes_nothing() (+9 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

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
Cohesion: 0.05
Nodes (28): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+20 more)

### Community 14 - "pytest"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (5): CodaLog, _finite(), test_a_file_that_shrinks_is_read_again(), test_incremental_reads_match_a_full_read(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (19): CodaCase, log_text(), make_case(), server(), _status(), test_average_rate_from_the_date_lines(), test_cauchy_window_does_not_cross_into_the_previous_stage(), test_diverged_cancelled_and_error() (+11 more)

### Community 19 - "numpy.py"
Cohesion: 0.05
Nodes (40): _check_order(), detect_format(), _hdf5_flavour(), read(), _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners() (+32 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 24 - "LEGOLAS"
Cohesion: 0.06
Nodes (39): LEGOLAS, _decode(), read(), Boundary, CellBlock, hex_face_grid(), box_with_inner(), files() (+31 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (18): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+10 more)

### Community 26 - "numpy.py"
Cohesion: 0.11
Nodes (21): first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box() (+13 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.08
Nodes (17): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy() (+9 more)

### Community 29 - "build_marca.py"
Cohesion: 0.10
Nodes (23): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+15 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (10): HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_stats(), _record_bytes(), _sample_matches(), scan() (+2 more)

### Community 33 - "FRODO"
Cohesion: 0.10
Nodes (5): log(), run(), FRODO, pylom_file(), test_round_trip_keeps_case_level_variables()

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.07
Nodes (18): case_ci_file(), _py_signature(), test_plot_state_draws_every_case(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script() (+10 more)

### Community 37 - "legolas/__init__.py"
Cohesion: 0.06
Nodes (20): read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian() (+12 more)

### Community 39 - "CODAStats"
Cohesion: 0.05
Nodes (5): CODAStats, _db(), test_per_case_tables_carry_the_df_cases_number(), _install_stub_modules(), reader()

### Community 40 - "pytest"
Cohesion: 0.06
Nodes (50): solution_nodes(), box_mesh(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron() (+42 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.21
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.16
Nodes (32): _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks() (+24 more)

### Community 49 - "read_solution"
Cohesion: 0.16
Nodes (10): _field(), read_mesh(), _read_records(), read_solution(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only(), test_real_sphere() (+2 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.11
Nodes (23): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+15 more)

### Community 52 - "subprocess"
Cohesion: 0.10
Nodes (16): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+8 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_coda_plot_state.py"
Cohesion: 0.26
Nodes (6): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_shape_tells_the_state_apart()

### Community 57 - "cgns.py"
Cohesion: 0.08
Nodes (20): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+12 more)

### Community 59 - "siluetas.py"
Cohesion: 0.08
Nodes (26): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+18 more)

### Community 62 - "FotR/__init__.py"
Cohesion: 0.07
Nodes (4): symlog(), BaseRing, __getattr__(), __getattr__()

### Community 63 - "GANDALF"
Cohesion: 0.08
Nodes (10): main(), case_dir(), generate(), root(), state(), submit(), GANDALF, key() (+2 more)

### Community 66 - "Census"
Cohesion: 0.05
Nodes (14): read_control_bcs(), read_ini_bcs(), _strip(), Census, index(), _vec(), DictVisualizer, add() (+6 more)

### Community 67 - "Locate"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 68 - "build_docs.py"
Cohesion: 0.13
Nodes (20): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+12 more)

### Community 70 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "viewer.py"
Cohesion: 0.11
Nodes (9): worst_cells(), _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info() (+1 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.14
Nodes (22): element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor() (+14 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.06
Nodes (23): control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for(), read_header_info() (+15 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.16
Nodes (6): _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - ".generate_folders"
Cohesion: 0.12
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control() (+3 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 94 - "aragorn.py"
Cohesion: 0.10
Nodes (4): halton(), member(), __getattr__(), xfoil_parser()

### Community 97 - "EarendilsLight"
Cohesion: 0.11
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - ".load"
Cohesion: 0.25
Nodes (4): _stats_variables(), primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible()

### Community 100 - "luminancia"
Cohesion: 0.33
Nodes (6): _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.10
Nodes (16): find_logs(), _criteria(), _get(), _read_dat(), read_log(), stage_text(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value() (+8 more)

### Community 109 - "BaseReader"
Cohesion: 0.08
Nodes (3): BaseReader, NUMPYFILEReader, test_parse_requires_df_cases()

### Community 110 - "MonitorHandle"
Cohesion: 0.16
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 116 - "BaseSets"
Cohesion: 0.07
Nodes (4): BaseSets, Horses3DSets, _slurm_cluster(), NUMPYFILESets

### Community 117 - "CODASets"
Cohesion: 0.14
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 119 - "_resolve_update_value"
Cohesion: 0.14
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 121 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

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
Cohesion: 0.14
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.22
Nodes (4): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone(), test_read_horses_hsol_header()

### Community 140 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 170 - "._normalise_cases_idx"
Cohesion: 0.16
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

## Knowledge Gaps
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `CODASingleSets`, `numpy.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `pytest`, `Backpack`, `CODAResiduals`, `HDF5reader`, `FotR/__init__.py`, `DifferentialOperators`, `Census`, `.create_final_tensor`, `aragorn.py`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `BaseReader`, `BaseSets`, `CODASets`, `test_sam_gardener.py`?**
  _High betweenness centrality (0.118) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `EarendilsLight`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `flow_coda.py`, `os`, `_centroids_from_conec`, `test_extract_inputs_is_atomic_per_case`, `flow_numpy.py`, `flow_pylom.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `aragorn.py`, `.extract_inputs`, `test_coda_single.py`, `FotR/__init__.py`, `GANDALF`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._