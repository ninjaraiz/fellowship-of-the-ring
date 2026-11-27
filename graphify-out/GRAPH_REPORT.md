# Graph Report - fellowship-of-the-ring  (2026-11-27)

## Corpus Check
- 107 files · ~232,318 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 246 files seen (24%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2883 nodes · 6204 edges · 154 communities (66 shown, 88 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 268 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `ee130917`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_horses3d_hsol.py
- Horses3DReader
- gandalf/generate_docs.py
- numpy.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- SAM
- ARAGORN
- FilenamePattern
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- Mesh
- pytest
- CodaLog
- test_legolas_locate.py
- test_coda_monitor.py
- test_rings_gandalf.py
- test_legolas_io.py
- Convert
- CODASingleSets
- test_legolas_solution.py
- Mesh
- Quality
- viewer.py
- test_horses2plt.py
- LEGOLAS
- gci_running
- .extract_inputs
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- os
- BaseReader
- Horses3DRing
- Resolution
- CaseRef
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- test_legolas_convert.py
- ndarray
- CODASingleReader
- MonitorHandle
- legolas/generate_docs.py
- NUMPYFILEReader
- ClusterPlotter
- .prepare
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- quality.py
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- .create_final_tensor
- coda_log.py
- _select_model_worker
- element_coords
- pattern_pocket_ant
- subprocess
- FotR/__init__.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- _FakeDB
- _Shortcut
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- .generate_folders
- CODAReader
- .restart_stalled_cases
- .surface_derivative
- read_header
- make_solver_repo
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- _install_stub_modules
- Viewer
- GmshCase
- test_coda_monitor.py
- ._normalise_cases_idx
- BaseStats
- marino2024_casos.py
- main
- ._save_figures
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- hex_corners
- _centroids_from_conec
- .restart_stalled_cases
- ._monitor_folders
- flow_pylom.py
- worst_cells
- .eval_formula
- ._static
- _StubReader
- test_fsp_report_and_load_campaign
- register_model
- _slurm_active_workdirs
- read_solution
- .load
- test_extract_inputs_is_atomic_per_case
- test_import_needs_the_standard_library_only

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 74 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 35 edges
8. `SAM` - 32 edges
9. `_generate()` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `state()` --calls--> `FRODO`  [INFERRED]
  examples/horses3d/marino2024_casos.py → FotR/characters/frodo.py
- `main()` --calls--> `GANDALF`  [EXTRACTED]
  examples/gci_codasingle.py → FotR/characters/gandalf.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (154 total, 88 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.21
Nodes (12): fortran_to_reader(), _stats_arrays(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files() (+4 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "numpy.py"
Cohesion: 0.04
Nodes (26): _load_fields(), _normalise_fields(), _save_fields(), CODASingleStats, gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression() (+18 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "SAM"
Cohesion: 0.08
Nodes (7): _current_slurm_cluster(), SAM, BaseSets, _slurm_cluster(), NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.06
Nodes (18): read_control_bcs(), read_ini_bcs(), _strip(), Census, _vec(), all_faces(), coincident_labels(), exterior_faces() (+10 more)

### Community 14 - "pytest"
Cohesion: 0.05
Nodes (33): gauss_lobatto(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_drops_variables_missing_in_some_case(), test_reduce_cases_rejects_bookkeeping_variables(), test_sample_on_rejects_an_unknown_target(), test_save_to_h5_writes_one_subgroup_per_case(), reader() (+25 more)

### Community 16 - "test_legolas_locate.py"
Cohesion: 0.16
Nodes (10): read_actuator_points(), lagrange(), bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra(), test_read_actuator_points() (+2 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (12): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+4 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (25): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+17 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.09
Nodes (8): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array(), detect_hex_order(), _trilinear_inverse()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.08
Nodes (32): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+24 more)

### Community 23 - "Mesh"
Cohesion: 0.08
Nodes (19): Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary(), section_faces() (+11 more)

### Community 25 - "viewer.py"
Cohesion: 0.11
Nodes (5): _label_better(), launch(), _normalise_node_fields(), Viewer, test_launch_reports_a_failing_server()

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.08
Nodes (37): LEGOLAS, Boundary, hex_face_grid(), first_node_fraction(), box_with_inner(), files(), _levels(), _need() (+29 more)

### Community 28 - "gci_running"
Cohesion: 0.20
Nodes (7): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _write_case(), _write_monitor(), _write_stage()

### Community 29 - ".extract_inputs"
Cohesion: 0.11
Nodes (10): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+2 more)

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.14
Nodes (7): HorsesLayout, IncompleteFileError, _layout_from_size(), _record_bytes(), _sample_matches(), scan(), _walk()

### Community 33 - "FRODO"
Cohesion: 0.09
Nodes (18): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+10 more)

### Community 36 - "os"
Cohesion: 0.05
Nodes (9): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _defined_zones(), _referenced_zones(), _strip_comment(), __getattr__() (+1 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.11
Nodes (5): Horses3DRing, is_finished(), test_cases_must_be_defined(), test_fsp_report_running_and_pending(), test_submit_cases_in_a_new_session()

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _collect(), _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.19
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.14
Nodes (30): _fake_sbatch(), _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks() (+22 more)

### Community 49 - "test_legolas_convert.py"
Cohesion: 0.26
Nodes (11): curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_vtk_tables_match_vtk(), test_vtm_has_the_volume_and_one_block_per_boundary(), test_vtu_lagrange_is_read_back_by_vtk() (+3 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 54 - "NUMPYFILEReader"
Cohesion: 0.08
Nodes (3): NUMPYFILEReader, PYLOMReader, test_parse_requires_df_cases()

### Community 57 - "cgns.py"
Cohesion: 0.05
Nodes (22): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+14 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "quality.py"
Cohesion: 0.13
Nodes (8): _angles(), _corner_triples(), _edges(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths(), _hex_directional()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 70 - "coda_log.py"
Cohesion: 0.14
Nodes (4): thrust_model_A(), find_logs(), _parse_date(), test_find_logs_sorts_by_job_id()

### Community 72 - "element_coords"
Cohesion: 0.19
Nodes (9): find_solutions(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_sensor_without_gradients(), test_surface_files_not_supported() (+1 more)

### Community 74 - "subprocess"
Cohesion: 0.12
Nodes (14): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+6 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 79 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 84 - "CODASets"
Cohesion: 0.11
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.14
Nodes (7): _name_index(), test_every_character_exposes_the_shortcut(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - ".generate_folders"
Cohesion: 0.09
Nodes (9): _block_key(), _control_keys(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _rewrite_control(), test_fsp_control() (+1 more)

### Community 89 - ".restart_stalled_cases"
Cohesion: 0.11
Nodes (11): _output_stage(), _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_patch_line_ignores_indented_lines() (+3 more)

### Community 91 - "read_header"
Cohesion: 0.18
Nodes (5): HorsesHeader, read_header(), test_header_fields(), test_incomplete_file(), test_not_a_horses_file()

### Community 92 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 96 - "Locate"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.16
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 108 - "marino2024_casos.py"
Cohesion: 0.27
Nodes (8): main(), case_dir(), generate(), root(), state(), submit(), test_richardson_needs_three_meshes(), test_richardson_rejects_an_unknown_triplet_mode()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "hex_corners"
Cohesion: 0.13
Nodes (6): _corner_ijk(), hex_corners(), hex_face_corners(), quad_corners(), tensor_index(), test_face_grids_point_outward()

### Community 118 - "_centroids_from_conec"
Cohesion: 0.22
Nodes (5): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry()

### Community 123 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 133 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 139 - "read_solution"
Cohesion: 0.17
Nodes (12): _field(), read_mesh(), _read_records(), read_solution(), _selection(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_real_fan_selection_only() (+4 more)

### Community 143 - ".load"
Cohesion: 0.20
Nodes (5): _stats_variables(), primitive_variables(), read_stats(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible()

## Knowledge Gaps
- **88 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `BaseReader`, `.create_final_tensor`, `EarendilsLight`, `Backpack`, `FotR/__init__.py`, `CODAResiduals`, `CODASingleSets`, `NUMPYFILEReader`, `HDF5reader`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.120) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `CODAResiduals` connect `CODAResiduals` to `FRODO`, `.get_all_final_residuals`, `test_coda_restart.py`, `MonitorServer`, `SAM`, `test_coda_monitor.py`, `Horses3DResiduals`, `server`, `.__init__`, `.restart_stalled_cases`, `.restart_stalled_cases`, `._monitor_folders`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `EarendilsLight`, `numpy.py`, `os`, `test_merge_datasets.py`, `SAM`, `FotR/__init__.py`, `marino2024_casos.py`, `BaseStats`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `test_extract_inputs_is_atomic_per_case`, `.copy`, `.__getattr__`, `_centroids_from_conec`, `.__init__`, `flow_pylom.py`, `.extract_inputs`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._