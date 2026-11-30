# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 111 files · ~235,137 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 251 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2938 nodes · 6314 edges · 159 communities (67 shown, 92 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 276 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `d1320e74`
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
- os
- ARAGORN
- FilenamePattern
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- box_mesh
- Mesh
- Census
- viewer.py
- test_horses2plt.py
- LEGOLAS
- CaseRef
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
- to_nodes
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
- main
- MonitorHandle
- legolas/generate_docs.py
- PYLOMReader
- ClusterPlotter
- .prepare
- GANDALF
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- numpy.py
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- .create_final_tensor
- CODASingleStats
- _select_model_worker
- pattern_pocket_ant
- build_gci_report.py
- os
- GIMLI
- server
- frodo_sam/generate_docs.py
- BaseSets
- _Shortcut
- test_coda_residuals_consistency.py
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- .generate_folders
- CODAReader
- re
- .surface_derivative
- .to_tecplot
- test_round_trip_of_the_g_in_the_mesh_name
- solver_tools/__init__.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- .__init__
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- types
- test_sam_greengauss.py
- Viewer
- ._save_figures
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- read_header
- Horses3DSets
- _install_stub_modules
- _centroids_from_conec
- _rewrite_control
- marino2024_casos.py
- .save_to_h5
- flow_coda.py
- .eval_formula
- BaseStats
- select_files
- gci_root
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- register_model
- control_text
- test_horses3d_hsol.py
- mesh_for
- BaseResiduals
- stage
- _collect
- is_loaded

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 80 edges
3. `Horses3DReader` - 69 edges
4. `Mesh` - 65 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 44 edges
7. `CODAResiduals` - 36 edges
8. `_generate()` - 31 edges
9. `_ring()` - 31 edges
10. `CODASets` - 30 edges

## Surprising Connections (you probably didn't know these)
- `state()` --calls--> `FRODO`  [INFERRED]
  examples/horses3d/marino2024_casos.py → FotR/characters/frodo.py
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

## Communities (159 total, 92 thin omitted)

### Community 0 - "read_solution"
Cohesion: 0.17
Nodes (14): read_solution(), to_nodes(), fortran_to_reader(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_layout_reused_between_selections(), test_les_viscosities_deduced_from_size(), test_mesh_and_solution_agree_node_by_node() (+6 more)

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
Cohesion: 0.09
Nodes (21): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo() (+13 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 14 - "pytest"
Cohesion: 0.06
Nodes (12): reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+4 more)

### Community 16 - "CellBlock"
Cohesion: 0.04
Nodes (30): Convert, _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read() (+22 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.11
Nodes (23): CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign() (+15 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (34): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+26 more)

### Community 20 - "Convert"
Cohesion: 0.13
Nodes (5): _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "box_mesh"
Cohesion: 0.08
Nodes (34): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+26 more)

### Community 23 - "Mesh"
Cohesion: 0.06
Nodes (27): merge_points(), Mesh, cell_info(), _corner_range(), face_geometry(), _hex_edges(), origin(), _row_boundary() (+19 more)

### Community 24 - "Census"
Cohesion: 0.08
Nodes (8): read_control_bcs(), read_ini_bcs(), _strip(), Census, _vec(), test_read_control_bcs(), test_read_control_bcs_unclosed(), test_read_ini_bcs()

### Community 25 - "viewer.py"
Cohesion: 0.18
Nodes (4): _label_better(), _normalise_fields(), _normalise_node_fields(), _save_fields()

### Community 26 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 27 - "LEGOLAS"
Cohesion: 0.12
Nodes (24): LEGOLAS, Boundary, box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case(), test_check_bcs_finds_each_problem() (+16 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.12
Nodes (10): log(), run(), log(), run(), log(), run(), juntar_db(), read_db_CODA() (+2 more)

### Community 30 - "Weapons"
Cohesion: 0.09
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.09
Nodes (14): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_mesh(), _read_records(), read_stats() (+6 more)

### Community 33 - "FRODO"
Cohesion: 0.06
Nodes (25): FRODO, gci_root(), test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases() (+17 more)

### Community 36 - "os"
Cohesion: 0.07
Nodes (6): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), _referenced_zones(), mesh_name_orders()

### Community 38 - "Horses3DRing"
Cohesion: 0.10
Nodes (5): Horses3DRing, _quoted(), test_fsp_report_and_load_campaign(), test_submit_cases_in_a_new_session(), _write_hsol()

### Community 39 - "Resolution"
Cohesion: 0.07
Nodes (3): Quality, Resolution, test_skin_friction()

### Community 40 - "to_nodes"
Cohesion: 0.22
Nodes (5): primitive_variables(), test_primitive_variables_free_stream(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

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
Nodes (31): _fake_sbatch(), _generate(), _keys(), make_solver_repo(), repo(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls() (+23 more)

### Community 49 - "pytest"
Cohesion: 0.10
Nodes (28): lagrange(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+20 more)

### Community 51 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 57 - "GANDALF"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "numpy.py"
Cohesion: 0.05
Nodes (35): _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian() (+27 more)

### Community 63 - "_write_stage"
Cohesion: 0.12
Nodes (8): gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_stage(), h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 74 - "build_gci_report.py"
Cohesion: 0.11
Nodes (11): thrust_model_A(), build(), build_cells(), code(), execute_notebook(), export_html(), main(), md() (+3 more)

### Community 75 - "os"
Cohesion: 0.12
Nodes (3): symlog(), __getattr__(), __getattr__()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.15
Nodes (9): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+1 more)

### Community 84 - "CODASets"
Cohesion: 0.09
Nodes (9): CODASets, db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable() (+1 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - ".generate_folders"
Cohesion: 0.12
Nodes (5): _control_keys(), _defined_zones(), _read_mesh_info(), _strip_comment(), test_fsp_control()

### Community 89 - "re"
Cohesion: 0.08
Nodes (15): _case_ci_file(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+7 more)

### Community 91 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 92 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.19
Nodes (9): make_mesh(), src(), test_generate_errors(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name(), _data(), test_reduced_scores_use_the_output_column() (+1 more)

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 108 - "test_sam_greengauss.py"
Cohesion: 0.38
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "read_header"
Cohesion: 0.19
Nodes (10): find_solutions(), read_header(), element_coords(), linear_q(), test_find_solutions(), test_header_name_padded_with_spaces(), test_incomplete_file(), test_not_a_horses_file() (+2 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 120 - "_rewrite_control"
Cohesion: 0.29
Nodes (5): _block_key(), _fmt(), _norm_key(), _rewrite_control(), test_rewrite_control_keeps_quoted_bang_and_adds_missing_keys()

### Community 122 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 128 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 133 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 143 - "test_horses3d_hsol.py"
Cohesion: 0.24
Nodes (6): gl_nodes(), _stats_arrays(), test_import_needs_numpy_only(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `BaseReader`, `.create_final_tensor`, `Backpack`, `os`, `BaseSets`, `CODASingleSets`, `re`, `HDF5reader`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `re`, `EarendilsLight`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `os`, `test_extract_inputs_is_atomic_per_case`, `os`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `flow_coda.py`, `_centroids_from_conec`, `.__init__`, `marino2024_casos.py`, `.extract_inputs`, `_write_stage`?**
  _High betweenness centrality (0.061) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 34 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `pattern_pocket_ant`, `pattern_pocket`, `HorsesLazyField`, `Weapons`, `.eval_formula`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._