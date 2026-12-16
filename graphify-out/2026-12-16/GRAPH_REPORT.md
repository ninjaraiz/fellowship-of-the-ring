# Graph Report - fellowship-of-the-ring  (2026-12-16)

## Corpus Check
- 128 files · ~292,831 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 67 file(s) not represented in the graph (top: (none) 29, .geo 12, .msh 8)

## Summary
- 3192 nodes · 6885 edges · 193 communities (82 shown, 111 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 312 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `1c2820ac`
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
- scene.py
- docs.yml
- test_numpy_reader.py
- topology.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- CaseRef
- test_legolas_io.py
- Convert
- Census
- BaseReader
- LEGOLAS
- .extract_inputs
- numpy.py
- test_coda_single.py
- build_marca.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- flow_horses3d.py
- XFoilCase
- ViewerServer
- residuals/coda.py
- legolas/__init__.py
- Horses3DRing
- CODAStats
- pytest
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- _Handler
- Backpack
- test_rings_horses3d.py
- read_solution
- ndarray
- test_rings_gandalf.py
- subprocess
- legolas/generate_docs.py
- test_coda_residuals_consistency.py
- ClusterPlotter
- .prepare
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
- .to_tecplot
- FilenamePattern
- _save_fields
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
- rings/horses3d.py
- census.py
- ._save_result
- subprocess
- make_solver_repo
- aragorn.py
- BaseStats
- CODAReader
- EarendilsLight
- test_real_sphere
- luminancia
- Quality
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- CODASingleReader
- _centroids_from_conec
- Viewer
- BaseReader
- MonitorHandle
- _dedent
- markdown
- .GMM
- _registry_entries
- flow_pylom.py
- test_coda_wall_integrals.py
- Horses3DSets
- coda_log.py
- select_files
- flujo_svg
- os
- os
- _vtk_to_pylom_eltype
- .get_all_final_residuals
- _install_stub_modules
- test_sam_gardener.py
- read_header
- ViewerHandle
- earendils_light.py
- _install_stub_modules
- test_sam_backpack_fixes.py
- ._job_name
- ._save_models
- test_sam_greengauss.py
- rings/__init__.py
- .save_to_h5
- _FakeReader
- ._df_case_idx
- pytest
- test_fsp_report_and_load_campaign
- _finite_range
- types
- control_text
- fuera_de_doc
- mesh_for
- stage
- test_id_groups_accepts_a_bare_integer
- _tam_png
- _collect

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 102 edges
2. `FRODO` - 86 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 56 edges
6. `CellBlock` - 44 edges
7. `SAM` - 44 edges
8. `_ring()` - 32 edges
9. `_generate()` - 32 edges
10. `CODAResiduals` - 32 edges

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

## Communities (193 total, 111 thin omitted)

### Community 0 - "_FakeDB"
Cohesion: 0.20
Nodes (15): CODASets, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx() (+7 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.04
Nodes (30): main(), CODASingleStats, gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case() (+22 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.09
Nodes (17): _assert_skipped_untouched(), case(), _FakeDB, _forbid_slurm(), _make_case(), on_flexo(), _snapshot(), test_dry_run_changes_nothing() (+9 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.08
Nodes (6): SAM, BaseSets, _slurm_cluster(), NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.06
Nodes (8): ARAGORN, preexec(), RunResult, test_default_n_cpus_reaches_the_process(), test_default_program_is_used(), test_no_cpu_limit_by_default(), test_no_program_at_all_is_a_clear_error(), test_program_argument_wins_over_default()

### Community 10 - "scene.py"
Cohesion: 0.13
Nodes (12): cell_info(), face_geometry(), _hex_edges(), origin(), _row_boundary(), _tris_per_face(), zone_faces(), zone_list() (+4 more)

### Community 11 - "docs.yml"
Cohesion: 0.06
Nodes (31): runs-on, steps, concurrency, cancel-in-progress, group, environment, needs, runs-on (+23 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.11
Nodes (12): merge_points(), section_faces(), all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys() (+4 more)

### Community 14 - "pytest"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (13): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+5 more)

### Community 18 - "CaseRef"
Cohesion: 0.06
Nodes (3): CaseRef, CODASingleSets, test_sets_imports_without_pylom()

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 23 - "BaseReader"
Cohesion: 0.08
Nodes (3): cp_crit(), BaseReader, PYLOMReader

### Community 24 - "LEGOLAS"
Cohesion: 0.06
Nodes (43): LEGOLAS, read(), _decode(), read(), Boundary, CellBlock, Mesh, hex_face_grid() (+35 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (23): juntar_db(), read_db_CODA(), read_db(), FRODO, db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux() (+15 more)

### Community 26 - "numpy.py"
Cohesion: 0.10
Nodes (26): first_node_fraction(), _corner_range(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box() (+18 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.10
Nodes (13): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_is_loaded_and_used() (+5 more)

### Community 29 - "build_marca.py"
Cohesion: 0.11
Nodes (21): categorica(), con_tam(), construir(), css_fuentes(), _friso(), friso_solo(), imagotipo(), isotipo() (+13 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.09
Nodes (14): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), read_stats() (+6 more)

### Community 33 - "flow_horses3d.py"
Cohesion: 0.20
Nodes (4): log(), run(), log(), run()

### Community 35 - "ViewerServer"
Cohesion: 0.07
Nodes (3): pack(), _Handler, ViewerServer

### Community 37 - "legolas/__init__.py"
Cohesion: 0.06
Nodes (22): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+14 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.10
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 40 - "pytest"
Cohesion: 0.08
Nodes (29): box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution(), test_series_lists_complete_autosaves_of_one_order() (+21 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.13
Nodes (34): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), src(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls() (+26 more)

### Community 49 - "read_solution"
Cohesion: 0.17
Nodes (11): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+3 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 51 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (22): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+14 more)

### Community 52 - "subprocess"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "test_coda_residuals_consistency.py"
Cohesion: 0.08
Nodes (21): _state_groups(), _labels(), test_absent_states_have_no_entry_and_outliers_are_kept(), test_groups_cover_every_case_once(), test_in_progress_gets_darker_with_stages(), test_plot_state_draws_every_case(), test_shape_tells_the_state_apart(), FakeDB (+13 more)

### Community 57 - "CellBlock"
Cohesion: 0.06
Nodes (25): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+17 more)

### Community 59 - "siluetas.py"
Cohesion: 0.08
Nodes (26): _anillos(), aragorn(), arco(), _bajo_cresta(), caminante(), circ(), compania(), compania_imagen() (+18 more)

### Community 62 - "FotR/__init__.py"
Cohesion: 0.10
Nodes (3): BaseRing, CODARing, test_expand_nodelist()

### Community 63 - "GANDALF"
Cohesion: 0.08
Nodes (8): case_dir(), generate(), root(), state(), submit(), halton(), member(), GANDALF

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 68 - "build_docs.py"
Cohesion: 0.15
Nodes (19): bilingue(), construir(), clases_de(), visor_json(), Datos, ejemplos(), ErrorDocs, ficha_api() (+11 more)

### Community 70 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 72 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 75 - "viewer.py"
Cohesion: 0.15
Nodes (5): _label_better(), _load_fields(), main(), _normalise_node_fields(), _solution_info()

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "test_horses3d_hsol.py"
Cohesion: 0.19
Nodes (15): element_coords(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_read_stats_layout_and_values() (+7 more)

### Community 84 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.16
Nodes (6): _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.11
Nodes (10): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+2 more)

### Community 88 - "census.py"
Cohesion: 0.21
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), _vec(), test_read_control_bcs(), test_read_ini_bcs()

### Community 91 - "subprocess"
Cohesion: 0.17
Nodes (6): launch(), launch(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_import_needs_numpy_only(), test_import_is_light()

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), test_submit_cases_checks_the_repository()

### Community 94 - "aragorn.py"
Cohesion: 0.10
Nodes (5): detail(), edge_contour(), write_loops(), __getattr__(), xfoil_parser()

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
Nodes (21): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value() (+13 more)

### Community 106 - "CODASingleReader"
Cohesion: 0.13
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

### Community 107 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 117 - "test_coda_wall_integrals.py"
Cohesion: 0.25
Nodes (5): db(), _FakeDB, _StubReader, test_plot_wall_integrals_missing_files_warn(), _write_wall()

### Community 120 - "coda_log.py"
Cohesion: 0.11
Nodes (7): case_ci_file(), find_logs(), key(), _parse_date(), _py_signature(), test_find_logs_sorts_by_job_id(), test_ci_file_follows_the_run_script()

### Community 122 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 123 - "flujo_svg"
Cohesion: 0.33
Nodes (4): flujo_svg(), caja(), pila(), flujo_vertical()

### Community 125 - "os"
Cohesion: 0.07
Nodes (6): symlog(), _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), mesh_name_orders(), pylom_file()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 130 - ".get_all_final_residuals"
Cohesion: 0.12
Nodes (10): CODAResiduals, test_plot_state_calculation_is_gone(), _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes() (+2 more)

### Community 132 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 133 - "read_header"
Cohesion: 0.17
Nodes (5): find_solutions(), HorsesHeader, read_header(), test_header_fields(), test_not_a_horses_file()

### Community 138 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 142 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 147 - "pytest"
Cohesion: 0.11
Nodes (21): test_primitive_variables_free_stream(), test_read_control_bcs_unclosed(), mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron() (+13 more)

### Community 148 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

## Knowledge Gaps
- **111 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `_FakeDB`, `Horses3DReader`, `.get_all_final_residuals`, `test_sam_gardener.py`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`, `CaseRef`, `pytest`, `.extract_inputs`, `numpy.py`, `Weapons`, `BaseSets`, `residuals/coda.py`, `Backpack`, `test_coda_residuals_consistency.py`, `HDF5reader`, `FotR/__init__.py`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `CODAReader`, `EarendilsLight`, `CODASingleReader`, `BaseReader`, `os`?**
  _High betweenness centrality (0.113) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `.extract_inputs` to `test_coda_single_sets.py`, `test_merge_datasets.py`, `os`, `test_coda_single.py`, `flow_horses3d.py`, `residuals/coda.py`, `test_id_groups_accepts_a_bare_integer`, `.copy`, `.__getattr__`, `GANDALF`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `BaseStats`, `EarendilsLight`, `flow_coda.py`, `CODASingleReader`, `_centroids_from_conec`, `flow_pylom.py`, `.__init__`, `os`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._