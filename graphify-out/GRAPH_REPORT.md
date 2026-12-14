# Graph Report - fellowship-of-the-ring  (2026-12-14)

## Corpus Check
- 127 files · ~284,961 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 66 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)

## Summary
- 3172 nodes · 6908 edges · 172 communities (79 shown, 93 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 308 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d46085c0`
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
- test_legolas_quality.py
- test_numpy_reader.py
- Mesh
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- _resolve_update_value
- numpy.py
- Convert
- CaseRef
- .restart_stalled_cases
- NUMPYFILEReader
- LEGOLAS
- .extract_inputs
- .to_tecplot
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
- CODAStats
- box_mesh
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
- FotR/__init__.py
- pytest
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
- test_coda_single.py
- .generate_folders
- .get_all_final_residuals
- ._save_result
- _Handler
- make_solver_repo
- BaseStats
- aragorn.py
- earendils_light.py
- EarendilsLight
- Horses3DSets
- marino2024_casos.py
- .do_GET
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODAReader
- luminancia
- PYLOMReader
- MonitorHandle
- legolas/generate_docs.py
- select_files
- .GMM
- _registry_entries
- _fake_sbatch
- BaseSets
- CODASets
- markdown
- _select_model_worker
- control_text
- mesh_for
- flujo_svg
- stage
- os
- _vtk_to_pylom_eltype
- .richardson
- read_header
- ViewerHandle
- _stage_label
- read_stats
- _install_stub_modules
- test_sam_backpack_fixes.py
- test_sam_gardener.py
- gci_root
- _collect
- test_sam_greengauss.py
- NUMPYReader
- test_coda_wall_integrals.py
- test_import_needs_numpy_only
- flow_numpy.py
- _install_stub_modules
- test_pylom_fixes.py
- test_richardson_recovers_a_known_order
- is_loaded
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
- `main()` --calls--> `GANDALF`  [EXTRACTED]
  examples/gci_codasingle.py → FotR/characters/gandalf.py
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

## Communities (172 total, 93 thin omitted)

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
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.10
Nodes (3): main(), SAM, lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "test_legolas_quality.py"
Cohesion: 0.15
Nodes (14): mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_inverted_cell_is_negative_and_an_error(), test_left_handed_blocks_are_turned_round(), test_non_affine_volume_is_exact() (+6 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.16
Nodes (27): _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_define_subset_overwrite(), test_extract_inputs_cases_idx_all() (+19 more)

### Community 13 - "Mesh"
Cohesion: 0.05
Nodes (28): merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin() (+20 more)

### Community 14 - "pytest"
Cohesion: 0.06
Nodes (12): reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+4 more)

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (4): CodaLog, _finite(), test_incremental_reads_match_a_full_read(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (17): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_diverged_cancelled_and_error(), test_find_logs_sorts_by_job_id() (+9 more)

### Community 18 - "_resolve_update_value"
Cohesion: 0.15
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 19 - "numpy.py"
Cohesion: 0.10
Nodes (26): read_control_keys(), _bc(), _cgns_node(), _cgns_str(), _face_rows(), _grid(), _inverse(), _need() (+18 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - ".restart_stalled_cases"
Cohesion: 0.17
Nodes (4): _output_stage(), _slurm_node_cpus(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 24 - "LEGOLAS"
Cohesion: 0.11
Nodes (22): LEGOLAS, Boundary, box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case(), test_check_bcs_finds_each_problem() (+14 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (18): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+10 more)

### Community 26 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 27 - "re"
Cohesion: 0.10
Nodes (12): _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs(), _slurm_cluster() (+4 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.13
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

### Community 29 - "build_marca.py"
Cohesion: 0.10
Nodes (22): categorica(), con_tam(), construir(), contraste(), css_fuentes(), divergente(), _friso(), friso_solo() (+14 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (11): _field(), HorsesLayout, is_finished(), _layout_from_size(), mesh_name_orders(), read_mesh(), _read_records(), _record_bytes() (+3 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (9): log(), run(), log(), run(), FRODO, test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_keys_in_another_form_are_joined_by_value(), test_parse_joins_by_folder_and_records_mesh() (+1 more)

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.10
Nodes (16): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+8 more)

### Community 37 - "legolas/__init__.py"
Cohesion: 0.04
Nodes (46): _newton_hex(), _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian() (+38 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.08
Nodes (4): Horses3DRing, test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 39 - "CODAStats"
Cohesion: 0.09
Nodes (3): CODAStats, _db(), test_per_case_tables_carry_the_df_cases_number()

### Community 40 - "box_mesh"
Cohesion: 0.08
Nodes (34): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+26 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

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

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.05
Nodes (33): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), GANDALF, CODASingleRing (+25 more)

### Community 52 - "viewer.py"
Cohesion: 0.07
Nodes (18): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+10 more)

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
Cohesion: 0.04
Nodes (32): detail(), edge_contour(), write_loops(), _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block() (+24 more)

### Community 59 - "siluetas.py"
Cohesion: 0.09
Nodes (25): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+17 more)

### Community 62 - "FotR/__init__.py"
Cohesion: 0.06
Nodes (4): symlog(), BaseRing, __getattr__(), __getattr__()

### Community 63 - "pytest"
Cohesion: 0.08
Nodes (26): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), test_primitive_variables_free_stream(), test_read_control_bcs_unclosed(), curved_box() (+18 more)

### Community 66 - "Census"
Cohesion: 0.05
Nodes (13): read_control_bcs(), read_ini_bcs(), _strip(), Census, index(), _vec(), DictVisualizer, add() (+5 more)

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (20): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+12 more)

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
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.12
Nodes (14): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+6 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (20): read_solution(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+12 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_coda_single.py"
Cohesion: 0.08
Nodes (18): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _rewrite_metadata(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx() (+10 more)

### Community 87 - ".generate_folders"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 94 - "aragorn.py"
Cohesion: 0.09
Nodes (5): halton(), member(), cp_crit(), __getattr__(), xfoil_parser()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (22): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_case_selection_errors() (+14 more)

### Community 108 - "luminancia"
Cohesion: 0.33
Nodes (6): _hex(), _lin(), luminancia(), _oklab(), rampa(), _rgb()

### Community 111 - "legolas/generate_docs.py"
Cohesion: 0.17
Nodes (11): _class_cards(), _dedent(), _formats(), _function_card(), _imports(), main(), _module_of(), _nested_aliases() (+3 more)

### Community 112 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 117 - "CODASets"
Cohesion: 0.11
Nodes (5): CODASets, _compressed(), test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 133 - "read_header"
Cohesion: 0.15
Nodes (6): find_solutions(), HorsesHeader, read_header(), test_find_solutions(), test_header_fields(), test_not_a_horses_file()

### Community 136 - "read_stats"
Cohesion: 0.22
Nodes (7): IncompleteFileError, read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 139 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 140 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 144 - "test_coda_wall_integrals.py"
Cohesion: 0.25
Nodes (5): db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall()

### Community 167 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

## Knowledge Gaps
- **93 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `test_sam_backpack_fixes.py`, `test_sam_gardener.py`, `test_sam_greengauss.py`, `CaseRef`, `NUMPYFILEReader`, `re`, `test_coda_single.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `legolas/__init__.py`, `Backpack`, `HDF5reader`, `FotR/__init__.py`, `pytest`, `DifferentialOperators`, `Census`, `.create_final_tensor`, `EarendilsLight`, `BaseSets`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `Horses3DReader` (e.g. with `SAM` and `test_geometric_g_from_name()`) actually correct?**
  _`Horses3DReader` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `CODAReader` connect `CODAReader` to `.extract_inputs`, `os`, `.load_vtu_from_stage`, `.__init__`, `test_coda_plot_state.py`, `NUMPYFILEReader`, `.extract_inputs`, `test_coda_single.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._