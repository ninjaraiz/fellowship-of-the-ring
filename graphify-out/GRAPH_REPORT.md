# Graph Report - fellowship-of-the-ring  (2026-11-25)

## Corpus Check
- 107 files · ~230,720 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 179 files seen (32%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2868 nodes · 6206 edges · 142 communities (65 shown, 77 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 269 edges (avg confidence: 0.87)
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
- test_rings_gandalf.py
- test_legolas_io.py
- Convert
- CODASingleSets
- test_legolas_solution.py
- NUMPYFILEReader
- test_legolas_census.py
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
- viewer.py
- FotR/__init__.py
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
- PYLOMReader
- ClusterPlotter
- gimli.py
- numpy.py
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
- .restart_stalled_cases
- .create_final_tensor
- rings/coda.py
- _select_model_worker
- pattern_pocket_ant
- subprocess
- rings/base.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- CODASingleStats
- _Shortcut
- HorsesLazyField
- _LazyModule
- ._normalise_cases_idx
- test_earendils_light.py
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
- _install_stub_modules
- Viewer
- GmshCase
- test_coda_monitor.py
- marino2024_casos.py
- ._monitor_folders
- _dedent
- pattern_pocket
- _registry_entries
- is_loaded
- BaseSets
- gci_root
- .eval_formula
- test_richardson_recovers_a_known_order
- _collect
- to_nodes
- test_sets_imports_without_pylom
- test_horses3d_hsol.py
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
1. `LEGOLAS` - 100 edges
2. `FRODO` - 71 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 36 edges
8. `SAM` - 35 edges
9. `_generate()` - 31 edges
10. `_ring()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `state()` --calls--> `FRODO`  [INFERRED]
  examples/horses3d/marino2024_casos.py → FotR/characters/frodo.py
- `main()` --calls--> `GANDALF`  [EXTRACTED]
  examples/gci_codasingle.py → FotR/characters/gandalf.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `test_round_trip_of_the_g_in_the_mesh_name()` --uses--> `Horses3DReader`  [INFERRED]
  FotR/tests/test_rings_horses3d.py → FotR/characters/readers/horses3d.py
- `LEGOLAS` --uses--> `Viewer`  [INFERRED]
  FotR/characters/legolas/__init__.py → FotR/characters/legolas/viewer.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (142 total, 77 thin omitted)

### Community 0 - "read_solution"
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
Cohesion: 0.09
Nodes (21): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo() (+13 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "CODASets"
Cohesion: 0.09
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.04
Nodes (28): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry() (+20 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.08
Nodes (9): reader(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises() (+1 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+13 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.07
Nodes (32): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+24 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.09
Nodes (32): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+24 more)

### Community 23 - "NUMPYFILEReader"
Cohesion: 0.08
Nodes (3): BaseReader, NUMPYFILEReader, test_parse_requires_df_cases()

### Community 24 - "test_legolas_census.py"
Cohesion: 0.08
Nodes (26): read_control_bcs(), read_ini_bcs(), _strip(), Boundary, box_with_inner(), files(), _levels(), _need() (+18 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 28 - "gci_running"
Cohesion: 0.20
Nodes (7): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _write_case(), _write_monitor(), _write_stage()

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.09
Nodes (15): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), mesh_name_orders(), read_mesh(), _read_records() (+7 more)

### Community 33 - ".extract_inputs"
Cohesion: 0.05
Nodes (34): log(), run(), log(), run(), log(), run(), read_db_CODA(), read_db() (+26 more)

### Community 35 - "viewer.py"
Cohesion: 0.05
Nodes (10): worst_cells(), pack(), _label_better(), _load_fields(), main(), _normalise_fields(), _normalise_node_fields(), _save_fields() (+2 more)

### Community 36 - "FotR/__init__.py"
Cohesion: 0.06
Nodes (7): log(), run(), juntar_db(), main(), symlog(), _load(), __getattr__()

### Community 37 - "read_header"
Cohesion: 0.16
Nodes (11): find_solutions(), read_header(), element_coords(), gl_nodes(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file() (+3 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (4): Horses3DRing, test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 39 - "numpy.py"
Cohesion: 0.05
Nodes (22): read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian() (+14 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (8): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.10
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.14
Nodes (31): _fake_sbatch(), _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks() (+23 more)

### Community 49 - "pytest"
Cohesion: 0.08
Nodes (44): LEGOLAS, curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+36 more)

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "numpy.py"
Cohesion: 0.05
Nodes (32): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+24 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "BaseRing"
Cohesion: 0.09
Nodes (3): BaseRing, test_expand_nodelist(), test_job_name_pairs_and_fallback()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 68 - ".restart_stalled_cases"
Cohesion: 0.14
Nodes (4): _current_slurm_cluster(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus()

### Community 70 - "rings/coda.py"
Cohesion: 0.20
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 74 - "subprocess"
Cohesion: 0.13
Nodes (13): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+5 more)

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
Cohesion: 0.16
Nodes (6): _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "_rewrite_control"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 89 - "residuals/coda.py"
Cohesion: 0.14
Nodes (8): _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 92 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.22
Nodes (7): make_mesh(), make_solver_repo(), repo(), src(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name()

### Community 94 - "solver_tools/__init__.py"
Cohesion: 0.11
Nodes (3): launch(), __getattr__(), xfoil_parser()

### Community 96 - "Locate"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 101 - "Viewer"
Cohesion: 0.10
Nodes (3): _solution_info(), Viewer, ViewerHandle

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 108 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 109 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 117 - "BaseSets"
Cohesion: 0.08
Nodes (3): BaseSets, _slurm_cluster(), NUMPYFILESets

### Community 125 - "gci_root"
Cohesion: 0.33
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 139 - "to_nodes"
Cohesion: 0.29
Nodes (3): to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_to_nodes_local_order()

### Community 143 - "test_horses3d_hsol.py"
Cohesion: 0.22
Nodes (9): primitive_variables(), _stats_arrays(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), test_real_fan_selection_only(), test_real_sphere() (+1 more)

## Knowledge Gaps
- **77 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `CODASets`, `CODASingleSets`, `NUMPYFILEReader`, `Weapons`, `PYLOMSets`, `.extract_inputs`, `FotR/__init__.py`, `Backpack`, `CODAResiduals`, `CODASingleReader`, `HDF5reader`, `BaseRing`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `rings/base.py`, `CODAReader`, `EarendilsLight`, `BaseSets`?**
  _High betweenness centrality (0.168) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `SAM`, `pattern_pocket_ant`, `.GMM`, `HorsesLazyField`, `pattern_pocket`, `.eval_formula`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `CODAResiduals` connect `CODAResiduals` to `.extract_inputs`, `.restart_stalled_cases`, `test_coda_restart.py`, `MonitorServer`, `SAM`, `test_coda_monitor.py`, `Horses3DResiduals`, `._monitor_folders`, `server`, `BaseResiduals`, `residuals/coda.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._