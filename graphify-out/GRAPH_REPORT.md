# Graph Report - fellowship-of-the-ring  (2026-11-25)

## Corpus Check
- 115 files · ~230,669 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 187 files seen (31%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2865 nodes · 6206 edges · 142 communities (62 shown, 80 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 268 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4e39841f`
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
- box_mesh
- test_legolas_io.py
- Convert
- CODASingleSets
- viewer.py
- NUMPYFILEReader
- LEGOLAS
- GIMLI
- test_horses2plt.py
- NUMPYReader
- gci_running
- test_rings_gandalf.py
- Weapons
- PYLOMSets
- solver_tools/horses3d.py
- .extract_inputs
- XFoilCase
- ViewerServer
- GANDALF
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
- NUMPYFILEReader
- ClusterPlotter
- .prepare
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- os
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- pack
- hex_face_grid
- .create_final_tensor
- .do_GET
- _select_model_worker
- BaseReader
- pattern_pocket_ant
- build_gci_report.py
- .restart_stalled_cases
- ._save_figures
- server
- frodo_sam/generate_docs.py
- CODASingleStats
- _Shortcut
- HorsesLazyField
- _LazyModule
- main
- test_earendils_light.py
- Viewer
- _rewrite_control
- CODAReader
- residuals/coda.py
- .surface_derivative
- read_header
- ._normalise_cases_idx
- solver_tools/__init__.py
- _Handler
- Locate
- EarendilsLight
- ._static
- _install_stub_modules
- ViewerHandle
- .load
- GmshCase
- test_coda_monitor.py
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- test_horses3d_hsol.py
- flow_coda.py
- _fake_sbatch
- _dedent
- test_fsp_report_and_load_campaign
- pattern_pocket
- _registry_entries
- register_model
- test_round_trip_of_the_g_in_the_mesh_name
- flow_horses3d.py
- flow_numpy.py
- gci_root
- .eval_formula
- flow_pylom.py
- test_richardson_recovers_a_known_order
- _collect
- test_sets_imports_without_pylom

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
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_horses3d.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_numpy.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_pylom.py → FotR/characters/frodo.py
- `test_expand_nodelist()` --uses--> `BaseRing`  [INFERRED]
  FotR/tests/test_rings_gandalf.py → FotR/characters/rings/base.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (142 total, 80 thin omitted)

### Community 0 - "read_solution"
Cohesion: 0.18
Nodes (14): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+6 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.05
Nodes (23): test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_drops_variables_missing_in_some_case() (+15 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.10
Nodes (18): _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo(), _snapshot() (+10 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "SAM"
Cohesion: 0.08
Nodes (5): SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "CODASets"
Cohesion: 0.09
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.14
Nodes (29): _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_define_subset_overwrite() (+21 more)

### Community 13 - "Mesh"
Cohesion: 0.04
Nodes (28): Census, _vec(), Mesh, cell_info(), _corner_range(), face_geometry(), origin(), _row_boundary() (+20 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.08
Nodes (9): reader(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises() (+1 more)

### Community 16 - "Resolution"
Cohesion: 0.07
Nodes (3): Quality, Resolution, test_skin_friction()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "box_mesh"
Cohesion: 0.08
Nodes (34): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+26 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (34): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+26 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "viewer.py"
Cohesion: 0.18
Nodes (4): _label_better(), _normalise_fields(), _normalise_node_fields(), _save_fields()

### Community 24 - "LEGOLAS"
Cohesion: 0.09
Nodes (28): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, box_with_inner(), files(), _levels() (+20 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 28 - "gci_running"
Cohesion: 0.20
Nodes (7): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _write_case(), _write_monitor(), _write_stage()

### Community 29 - "test_rings_gandalf.py"
Cohesion: 0.11
Nodes (23): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+15 more)

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.10
Nodes (12): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), _record_bytes() (+4 more)

### Community 33 - ".extract_inputs"
Cohesion: 0.10
Nodes (24): juntar_db(), read_db_CODA(), read_db(), FRODO, db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx() (+16 more)

### Community 36 - "GANDALF"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 37 - "read_header"
Cohesion: 0.16
Nodes (11): find_solutions(), read_header(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file() (+3 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.08
Nodes (3): Horses3DRing, _quoted(), _read_mesh_info()

### Community 39 - "numpy.py"
Cohesion: 0.06
Nodes (36): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange() (+28 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.16
Nodes (7): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.12
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.17
Nodes (28): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped() (+20 more)

### Community 49 - "pytest"
Cohesion: 0.11
Nodes (26): curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk(), test_vtm_has_the_volume_and_one_block_per_boundary() (+18 more)

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 57 - "cgns.py"
Cohesion: 0.05
Nodes (24): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+16 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "os"
Cohesion: 0.05
Nodes (8): symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), __getattr__(), mesh_name_orders()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 68 - "hex_face_grid"
Cohesion: 0.10
Nodes (10): _corner_ijk(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), _hex_edges(), test_face_grids_point_outward() (+2 more)

### Community 74 - "build_gci_report.py"
Cohesion: 0.12
Nodes (11): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+3 more)

### Community 75 - ".restart_stalled_cases"
Cohesion: 0.20
Nodes (3): _output_stage(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "_rewrite_control"
Cohesion: 0.16
Nodes (8): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _rewrite_control(), _strip_comment(), test_rewrite_control_keeps_quoted_bang_and_adds_missing_keys()

### Community 89 - "residuals/coda.py"
Cohesion: 0.10
Nodes (14): launch(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+6 more)

### Community 92 - "._normalise_cases_idx"
Cohesion: 0.18
Nodes (4): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), _StubReader

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.14
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 105 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 108 - "test_horses3d_hsol.py"
Cohesion: 0.18
Nodes (10): primitive_variables(), _stats_arrays(), test_import_needs_numpy_only(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), test_real_fan_selection_only() (+2 more)

### Community 110 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 116 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.22
Nodes (7): make_mesh(), make_solver_repo(), repo(), src(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name()

### Community 125 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

## Knowledge Gaps
- **80 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `.extract_inputs`, `DictVisualizer`, `DifferentialOperators`, `EarendilsLight`, `.create_final_tensor`, `Backpack`, `CODASets`, `CODAResiduals`, `CODASingleReader`, `CODASingleSets`, `NUMPYFILEReader`, `Weapons`, `CODAReader`, `residuals/coda.py`, `HDF5reader`, `os`, `PYLOMSets`?**
  _High betweenness centrality (0.134) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `SAM`, `BaseReader`, `test_rings_horses3d.py`, `test_round_trip_of_the_g_in_the_mesh_name`, `test_horses2plt.py`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `.extract_inputs` to `residuals/coda.py`, `flow_pylom.py`, `.__getattr__`, `EarendilsLight`, `test_merge_datasets.py`, `LazyRegistry`, `test_coda_single_sets.py`, `SAM`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `flow_coda.py`, `CODASingleReader`, `.__init__`, `flow_horses3d.py`, `flow_numpy.py`, `os`, `.copy`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._