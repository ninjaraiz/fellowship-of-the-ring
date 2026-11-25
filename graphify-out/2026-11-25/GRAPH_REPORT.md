# Graph Report - fellowship-of-the-ring  (2026-11-25)

## Corpus Check
- 115 files · ~230,672 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 187 files seen (31%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2867 nodes · 6206 edges · 152 communities (63 shown, 89 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 268 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6e4e749b`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- read_solution
- Horses3DReader
- gandalf/generate_docs.py
- test_coda_single_sets.py
- test_merge_datasets.py
- test_coda_restart.py
- MonitorServer
- SAM
- ARAGORN
- FilenamePattern
- CODAStats
- CODASets
- test_numpy_reader.py
- Mesh
- test_coda_subsets.py
- CodaLog
- Resolution
- test_coda_monitor.py
- main
- test_legolas_io.py
- Convert
- CODASingleSets
- test_legolas_solution.py
- NUMPYFILEReader
- LEGOLAS
- GIMLI
- test_horses2plt.py
- coda_log.py
- gci_running
- GANDALF
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- .extract_inputs
- XFoilCase
- ViewerServer
- os
- read_header
- Horses3DRing
- numpy.py
- CaseRef
- Horses3DResiduals
- Backpack
- GANDALF
- earendils_light.py
- _Fake
- CODAResiduals
- Backpack
- test_rings_horses3d.py
- pytest
- ndarray
- CODASingleReader
- MonitorHandle
- legolas/generate_docs.py
- pack
- ClusterPlotter
- gimli.py
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- BaseRing
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- census.py
- .create_final_tensor
- Quality
- _select_model_worker
- BaseReader
- pattern_pocket_ant
- build_gci_report.py
- Convert
- ._save_figures
- server
- frodo_sam/generate_docs.py
- CODASingleStats
- _Shortcut
- HorsesLazyField
- _LazyModule
- ._normalise_cases_idx
- test_earendils_light.py
- .load
- _rewrite_control
- CODAReader
- residuals/coda.py
- .surface_derivative
- read_header
- test_round_trip_of_the_g_in_the_mesh_name
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- _control_keys
- _install_stub_modules
- Viewer
- GmshCase
- test_coda_monitor.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- test_import_needs_numpy_only
- flow_coda.py
- _fake_sbatch
- _dedent
- test_fsp_report_and_load_campaign
- pattern_pocket
- _registry_entries
- make_solver_repo
- earendils_light.py
- flow_horses3d.py
- flow_numpy.py
- gci_root
- .eval_formula
- flow_pylom.py
- test_richardson_recovers_a_known_order
- _collect
- to_nodes
- test_sets_imports_without_pylom
- test_real_sphere
- BaseResiduals
- test_case_ref_rereads_when_nothing_is_materialised
- test_compute_var_broadcasts_a_scalar_expression
- test_create_jset_drops_variables_missing_in_some_case
- test_plot_wall_integrals_is_available
- test_richardson_reports_nan_when_two_meshes_agree
- test_richardson_rejects_meshes_that_do_not_refine
- test_richardson_all_mode_enumerates_every_combination
- test_richardson_all_mode_finds_wider_refinement_ratios

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 107 edges
2. `FRODO` - 72 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 36 edges
8. `SAM` - 35 edges
9. `_ring()` - 31 edges
10. `_generate()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `GANDALF`  [EXTRACTED]
  examples/gci_codasingle.py → FotR/characters/gandalf.py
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
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (152 total, 89 thin omitted)

### Community 0 - "read_solution"
Cohesion: 0.23
Nodes (14): read_solution(), fortran_to_reader(), _stats_arrays(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_read_stats_layout_and_values() (+6 more)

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
Cohesion: 0.09
Nodes (7): MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "SAM"
Cohesion: 0.09
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 11 - "CODASets"
Cohesion: 0.09
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.04
Nodes (30): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry() (+22 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.08
Nodes (9): reader(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises() (+1 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.13
Nodes (12): CodaCase, make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_finished_and_limit(), test_live_rate_and_eta(), test_loading_then_pending_without_log() (+4 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.05
Nodes (42): _check_order(), detect_format(), _hdf5_flavour(), read(), _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners() (+34 more)

### Community 20 - "Convert"
Cohesion: 0.13
Nodes (5): _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.12
Nodes (21): solution_nodes(), box_mesh(), write_stats_file(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial() (+13 more)

### Community 24 - "LEGOLAS"
Cohesion: 0.06
Nodes (40): LEGOLAS, _decode(), read(), Boundary, CellBlock, hex_face_grid(), box_with_inner(), files() (+32 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "coda_log.py"
Cohesion: 0.15
Nodes (4): find_logs(), _finite(), _parse_date(), test_find_logs_sorts_by_job_id()

### Community 28 - "gci_running"
Cohesion: 0.20
Nodes (7): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _write_case(), _write_monitor(), _write_stage()

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.13
Nodes (10): _field(), HorsesLayout, _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches(), scan() (+2 more)

### Community 33 - ".extract_inputs"
Cohesion: 0.10
Nodes (24): juntar_db(), read_db_CODA(), read_db(), FRODO, db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx() (+16 more)

### Community 36 - "os"
Cohesion: 0.10
Nodes (4): main(), symlog(), __getattr__(), xfoil_parser()

### Community 37 - "read_header"
Cohesion: 0.16
Nodes (11): find_solutions(), read_header(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file() (+3 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (4): Horses3DRing, _quoted(), is_finished(), test_submit_cases_in_a_new_session()

### Community 39 - "numpy.py"
Cohesion: 0.06
Nodes (36): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+28 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.11
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.20
Nodes (22): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped() (+14 more)

### Community 49 - "pytest"
Cohesion: 0.09
Nodes (29): mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_gauss_lobatto_integrates_degree_2n_minus_1(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_left_handed_blocks_are_turned_round(), test_non_affine_volume_is_exact() (+21 more)

### Community 50 - "ndarray"
Cohesion: 0.14
Nodes (3): ClusterMetrics, GMMModel, register_model()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (3): ClusterDataset, GIMLI, _resolve_scaler()

### Community 57 - "cgns.py"
Cohesion: 0.10
Nodes (17): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+9 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "BaseRing"
Cohesion: 0.05
Nodes (27): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), CODASingleRing, __getattr__(), _cases(), _ring() (+19 more)

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 68 - "census.py"
Cohesion: 0.21
Nodes (6): read_control_bcs(), read_ini_bcs(), _strip(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 70 - "Quality"
Cohesion: 0.08
Nodes (6): Quality, worst_cells(), _label_better(), _load_fields(), _normalise_fields(), _normalise_node_fields()

### Community 74 - "build_gci_report.py"
Cohesion: 0.08
Nodes (17): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+9 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "._normalise_cases_idx"
Cohesion: 0.18
Nodes (4): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), _StubReader

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 86 - ".load"
Cohesion: 0.25
Nodes (3): IncompleteFileError, read_stats(), _selection()

### Community 87 - "_rewrite_control"
Cohesion: 0.12
Nodes (9): _block_key(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control(), _strip_comment() (+1 more)

### Community 89 - "residuals/coda.py"
Cohesion: 0.11
Nodes (11): _output_stage(), _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_patch_line_ignores_indented_lines() (+3 more)

### Community 92 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.38
Nodes (5): make_mesh(), test_generate_errors(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name()

### Community 94 - "solver_tools/__init__.py"
Cohesion: 0.10
Nodes (3): RunResult, _slurm_cluster(), __getattr__()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 105 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 110 - "_fake_sbatch"
Cohesion: 0.22
Nodes (6): _fake_sbatch(), test_submit_cases_chain_after_a_finished_or_failed_order(), test_submit_cases_chains_the_orders(), test_submit_cases_runs_run_sh(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 116 - "make_solver_repo"
Cohesion: 0.33
Nodes (4): make_solver_repo(), repo(), src(), test_submit_cases_checks_the_repository()

### Community 125 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 139 - "to_nodes"
Cohesion: 0.29
Nodes (3): to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_to_nodes_local_order()

### Community 143 - "test_real_sphere"
Cohesion: 0.29
Nodes (5): primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

## Knowledge Gaps
- **89 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `.extract_inputs`, `DictVisualizer`, `DifferentialOperators`, `os`, `.create_final_tensor`, `EarendilsLight`, `Backpack`, `CODASets`, `CODAResiduals`, `CODASingleReader`, `Weapons`, `CODASingleSets`, `NUMPYFILEReader`, `CODAReader`, `HDF5reader`, `BaseRing`, `PYLOMSets`?**
  _High betweenness centrality (0.179) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `SAM`, `pattern_pocket_ant`, `.GMM`, `HorsesLazyField`, `pattern_pocket`, `.eval_formula`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `BaseSets` connect `SAM` to `._normalise_cases_idx`, `.__init__`, `CODASets`, `.add_aux`, `CODASingleSets`, `test_horses2plt.py`, `.plot_wall_integrals`, `.create_jset`, `solver_tools/__init__.py`, `PYLOMSets`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._