# Graph Report - fellowship-of-the-ring  (2026-12-11)

## Corpus Check
- 108 files · ~235,614 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 180 files seen (32%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2929 nodes · 6383 edges · 131 communities (65 shown, 66 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 300 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `13d8b30b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_horses3d_hsol.py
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
- test_legolas_solution.py
- topology.py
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
- os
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
- BaseStats
- ndarray
- CODASingleReader
- MonitorHandle
- legolas/generate_docs.py
- .get_all_final_residuals
- ClusterPlotter
- .prepare
- CODASingleReader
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
- BaseReader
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
- read_stats
- marino2024_casos.py
- Viewer
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- _vtk_to_pylom_eltype
- .surface_derivative
- flow_pylom.py
- _dedent
- .GMM
- _registry_entries
- test_fsp_report_and_load_campaign
- register_model
- _stage_label
- os
- ViewerHandle
- .__init__
- test_extract_inputs_is_atomic_per_case
- read_solution
- box_mesh

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 101 edges
2. `FRODO` - 83 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `CODAResiduals` - 39 edges
8. `SAM` - 36 edges
9. `CODASets` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_pylom.py → FotR/characters/frodo.py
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

## Communities (131 total, 66 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.14
Nodes (19): find_solutions(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_find_solutions(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor() (+11 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.04
Nodes (28): gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code() (+20 more)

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
Cohesion: 0.08
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "_vtk_to_pylom_eltype"
Cohesion: 0.10
Nodes (9): CODASets, _compressed(), db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "CellBlock"
Cohesion: 0.05
Nodes (18): Census, _vec(), Mesh, cell_info(), _corner_range(), _row_boundary(), section_faces(), all_faces() (+10 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.08
Nodes (9): reader(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises() (+1 more)

### Community 15 - "CodaLog"
Cohesion: 0.10
Nodes (3): CodaLog, _finite(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.05
Nodes (33): case_dir(), generate(), root(), state(), submit(), thrust_model_A(), GANDALF, CODASingleRing (+25 more)

### Community 19 - "numpy.py"
Cohesion: 0.08
Nodes (31): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), _bc(), _cgns_node(), _cgns_str() (+23 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.10
Nodes (17): read_control_keys(), _structured_faces(), linear(), test_from_control(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial() (+9 more)

### Community 24 - ".stage_difference_stats_variable"
Cohesion: 0.08
Nodes (31): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, hex_face_grid(), box_with_inner(), files() (+23 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.10
Nodes (18): juntar_db(), read_db_CODA(), read_db(), db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+10 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 27 - "residuals/coda.py"
Cohesion: 0.08
Nodes (12): launch(), _save_fields(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus() (+4 more)

### Community 28 - "test_coda_single.py"
Cohesion: 0.12
Nodes (12): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry(), test_mesh_map_is_loaded_and_used(), test_unfinished_case_is_extracted_from_the_stages_it_has() (+4 more)

### Community 29 - "numpy.py"
Cohesion: 0.13
Nodes (20): _arc(), first_node_fraction(), _hex_directional(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_report_and_fields(), test_show_ships_fields_to_the_server_process() (+12 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.12
Nodes (12): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), _record_bytes() (+4 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (10): log(), run(), log(), run(), FRODO, test_df_state_is_ordered_by_case_idx(), test_mesh_map_falls_back_to_the_local_copy(), test_mesh_map_keys_in_another_form_are_joined_by_value() (+2 more)

### Community 36 - "os"
Cohesion: 0.06
Nodes (14): main(), symlog(), _case_ci_file(), __getattr__(), __getattr__(), FakeDB, make_case(), res() (+6 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.11
Nodes (4): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 39 - "Resolution"
Cohesion: 0.06
Nodes (20): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+12 more)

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
Cohesion: 0.13
Nodes (31): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), src(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls() (+23 more)

### Community 49 - "BaseStats"
Cohesion: 0.11
Nodes (29): test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+21 more)

### Community 51 - "CODASingleReader"
Cohesion: 0.13
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 57 - "CODASingleReader"
Cohesion: 0.04
Nodes (31): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+23 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "rings/horses3d.py"
Cohesion: 0.06
Nodes (8): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _defined_zones(), _referenced_zones(), _strip_comment(), mesh_name_orders()

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 68 - "viewer.py"
Cohesion: 0.16
Nodes (3): _load_fields(), main(), _solution_info()

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "viewer.py"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "CODASets"
Cohesion: 0.18
Nodes (4): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), _StubReader

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.09
Nodes (9): _block_key(), _control_keys(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control(), test_fsp_control() (+1 more)

### Community 89 - ".restart_stalled_cases"
Cohesion: 0.12
Nodes (7): _output_stage(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 91 - "numpy.py"
Cohesion: 0.18
Nodes (5): HorsesHeader, read_header(), test_header_fields(), test_incomplete_file(), test_not_a_horses_file()

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), test_submit_cases_checks_the_repository()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "read_stats"
Cohesion: 0.28
Nodes (6): read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (21): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_cauchy_check_is_max_deviation_from_the_current_value() (+13 more)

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

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 135 - ".__init__"
Cohesion: 0.18
Nodes (3): _label_better(), _normalise_fields(), _normalise_node_fields()

### Community 143 - "read_solution"
Cohesion: 0.19
Nodes (8): primitive_variables(), read_solution(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere(), test_to_nodes_local_order()

### Community 161 - "box_mesh"
Cohesion: 0.09
Nodes (23): face_geometry(), origin(), _tris_per_face(), zone_faces(), zone_list(), box_mesh(), _get(), server() (+15 more)

## Knowledge Gaps
- **66 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `pandas` to `Horses3DReader`, `_vtk_to_pylom_eltype`, `CODASingleSets`, `topology.py`, `residuals/coda.py`, `Weapons`, `BaseSets`, `FRODO`, `os`, `Backpack`, `CODAResiduals`, `CODASingleReader`, `HDF5reader`, `rings/horses3d.py`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `CODAReader`, `EarendilsLight`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.13793103448275862 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `LazyRegistry`, `EarendilsLight`, `test_coda_single_sets.py`, `os`, `test_merge_datasets.py`, `flow_coda.py`, `pandas`, `_centroids_from_conec`, `CODAStats`, `flow_pylom.py`, `test_rings_gandalf.py`, `CODASingleReader`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `.extract_inputs`, `residuals/coda.py`, `test_coda_single.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `CODAResiduals` connect `CODAResiduals` to `LazyRegistry`, `FRODO`, `os`, `test_coda_restart.py`, `MonitorServer`, `pandas`, `test_coda_monitor.py`, `Horses3DResiduals`, `.surface_derivative`, `server`, `.get_df_residuals_from_txt`, `.__init__`, `.get_all_final_residuals`, `.restart_stalled_cases`, `residuals/coda.py`, `test_coda_single.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._