# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 128 files · ~295,803 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3202 nodes · 6923 edges · 171 communities (79 shown, 92 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 316 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7ca87d46`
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
- hex_corners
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
- aragorn.py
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
- rings/coda.py
- Mesh
- Horses3DRing
- CODAStats
- pytest
- Horses3DResiduals
- Backpack
- GANDALF
- test_earendils_light.py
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
- earendils_light.py
- build_docs.py
- .create_final_tensor
- .__init__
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
- _name_index
- ._render_live
- rings/horses3d.py
- test_pylom_fixes.py
- ._save_result
- test_coda_residuals_plot.py
- make_solver_repo
- test_sam_hdf5reader.py
- CODASingleStats
- fig2_sampling.py
- EarendilsLight
- test_real_sphere
- luminancia
- quality.py
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
- _centroids_from_conec
- Viewer
- ._df_case_idx
- MonitorHandle
- _dedent
- markdown
- .GMM
- _registry_entries
- FotR/__init__.py
- is_loaded
- BaseReader
- ._normalise_cases_idx
- BaseSets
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
- test_sam_gardener.py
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
- fuera_de_doc

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 102 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 56 edges
6. `CellBlock` - 45 edges
7. `SAM` - 44 edges
8. `_ring()` - 33 edges
9. `_generate()` - 32 edges
10. `CODAResiduals` - 32 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `test_plot_state_calculation_is_gone()` --uses--> `CODAResiduals`  [INFERRED]
  FotR/tests/test_coda_residuals_consistency.py → FotR/characters/residuals/coda.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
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

## Communities (171 total, 92 thin omitted)

### Community 0 - "CODASets"
Cohesion: 0.07
Nodes (10): CODASets, _compressed(), db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty() (+2 more)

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
Cohesion: 0.08
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "hex_corners"
Cohesion: 0.10
Nodes (8): _corner_ijk(), hex_corners(), hex_face_corners(), quad_corners(), tensor_index(), test_face_grids_point_outward(), bulged_pair(), test_horses3d_ad_loses_a_point_between_chord_and_arc()

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.04
Nodes (26): Census, _vec(), cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary() (+18 more)

### Community 14 - "pytest"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (15): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+7 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (32): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+24 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 21 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 24 - "LEGOLAS"
Cohesion: 0.10
Nodes (27): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, hex_face_grid(), box_with_inner(), files(), _levels() (+19 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "numpy.py"
Cohesion: 0.07
Nodes (27): _newton_trilinear(), read_actuator_points(), detect_hex_order(), _trilinear_inverse(), first_node_fraction(), mapping(), test_points_in_a_curved_box(), test_read_actuator_points() (+19 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.06
Nodes (23): _vtk_to_pylom_eltype(), gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _rewrite_metadata(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry() (+15 more)

### Community 29 - "build_marca.py"
Cohesion: 0.11
Nodes (21): categorica(), con_tam(), construir(), css_fuentes(), _friso(), friso_solo(), imagotipo(), isotipo() (+13 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.09
Nodes (14): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), read_stats() (+6 more)

### Community 33 - "viewer.py"
Cohesion: 0.08
Nodes (8): _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields(), _solution_info(), ViewerServer

### Community 35 - "rings/coda.py"
Cohesion: 0.20
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 37 - "Mesh"
Cohesion: 0.06
Nodes (26): merge_points(), read(), _decode(), read(), Boundary, CellBlock, Mesh, test_compare_renumbered_and_other_order() (+18 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.12
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "pytest"
Cohesion: 0.05
Nodes (54): gauss_lobatto(), solution_nodes(), _stats_variables(), box_mesh(), test_primitive_variables_free_stream(), test_ansa_g4_msh_becomes_the_cgns_mesh(), mapped_box(), test_aspect_ratio_skewness_and_neighbours() (+46 more)

### Community 44 - "test_earendils_light.py"
Cohesion: 0.13
Nodes (8): _is_opaque(), _parameters(), _signature(), test_every_character_exposes_the_shortcut(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.11
Nodes (38): _define_blocks(), _fake_sbatch(), _generate(), _generate_sector(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error() (+30 more)

### Community 49 - "read_solution"
Cohesion: 0.17
Nodes (11): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+3 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+13 more)

### Community 52 - "subprocess"
Cohesion: 0.08
Nodes (16): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+8 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_sam_gmm.py"
Cohesion: 0.47
Nodes (3): _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 57 - "CellBlock"
Cohesion: 0.08
Nodes (20): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+12 more)

### Community 58 - "Solution"
Cohesion: 0.05
Nodes (4): pack(), _finite_range(), Solution, _Handler

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "test_save_to_npy.py"
Cohesion: 0.07
Nodes (27): _FakeDB, _install_stub_modules(), _load_codasets(), _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises() (+19 more)

### Community 63 - "GANDALF"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (19): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+11 more)

### Community 72 - "test_coda_plot_state.py"
Cohesion: 0.21
Nodes (7): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_plot_state_draws_every_case(), test_shape_tells_the_state_apart()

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
Cohesion: 0.19
Nodes (15): element_coords(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_read_stats_layout_and_values() (+7 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 85 - "_name_index"
Cohesion: 0.29
Nodes (5): _collect(), _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite()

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
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "test_real_sphere"
Cohesion: 0.33
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 100 - "luminancia"
Cohesion: 0.25
Nodes (8): contraste(), divergente(), _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 101 - "quality.py"
Cohesion: 0.06
Nodes (12): _angles(), _corner_triples(), _edges(), _hex_jacobian(), lagrange(), _linear_jacobian(), Quality, worst_cells() (+4 more)

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (22): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+14 more)

### Community 107 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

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
Cohesion: 0.13
Nodes (5): juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__()

### Community 118 - "._normalise_cases_idx"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 120 - "test_coda_residuals_consistency.py"
Cohesion: 0.12
Nodes (13): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+5 more)

### Community 121 - "FRODO"
Cohesion: 0.08
Nodes (9): log(), run(), log(), run(), log(), run(), FRODO, test_df_state_is_ordered_by_case_idx() (+1 more)

### Community 122 - "sets/horses3d.py"
Cohesion: 0.12
Nodes (3): cp_crit(), __getattr__(), xfoil_parser()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 125 - "BaseRing"
Cohesion: 0.09
Nodes (3): BaseRing, test_expand_nodelist(), test_job_name_pairs_and_fallback()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 132 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 133 - "read_header"
Cohesion: 0.17
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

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
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `CODASets`, `Horses3DReader`, `test_sam_gardener.py`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `DictVisualizer`, `numpy.py`, `Weapons`, `BaseSets`, `Backpack`, `CaseRef`, `test_sam_gmm.py`, `HDF5reader`, `DifferentialOperators`, `.create_final_tensor`, `.__init__`, `test_coda_residuals_plot.py`, `test_sam_hdf5reader.py`, `EarendilsLight`, `CODASingleReader`, `FotR/__init__.py`, `BaseReader`, `BaseSets`, `test_coda_residuals_consistency.py`, `FRODO`, `BaseRing`?**
  _High betweenness centrality (0.179) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `CODASets` be split into smaller, more focused modules?**
  _Cohesion score 0.07394957983193277 - nodes in this community are weakly interconnected._
- **Why does `Weapons` connect `Weapons` to `test_coda_residuals_consistency.py`, `._save_result`, `.create_final_tensor`, `os`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `test_rings_horses3d.py`, `test_horses2plt.py`, `BaseReader`, `os`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._