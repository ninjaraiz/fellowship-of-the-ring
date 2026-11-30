# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 110 files · ~234,897 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 250 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2933 nodes · 6304 edges · 155 communities (68 shown, 87 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 276 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `4804629b`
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
- Quality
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
- test_earendils_light.py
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
- gimli.py
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- quality.py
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
- earendils_light.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- ._render_live
- _Shortcut
- test_coda_residuals_consistency.py
- HorsesLazyField
- _LazyModule
- CODASets
- _name_index
- rings/horses3d.py
- CODAReader
- re
- .surface_derivative
- ._normalise_cases_idx
- test_round_trip_of_the_g_in_the_mesh_name
- solver_tools/__init__.py
- _Handler
- test_legolas_locate.py
- EarendilsLight
- _FakeDB
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- types
- test_sam_greengauss.py
- .fit
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- read_header
- _install_stub_modules
- _centroids_from_conec
- _fake_sbatch
- marino2024_casos.py
- .save_to_h5
- flow_coda.py
- .eval_formula
- test_sam_gardener.py
- flow_numpy.py
- _StubReader
- reader
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- test_horses3d_hsol.py
- BaseResiduals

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
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (155 total, 87 thin omitted)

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
Cohesion: 0.04
Nodes (28): gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code() (+20 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.09
Nodes (21): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo() (+13 more)

### Community 6 - "MonitorServer"
Cohesion: 0.09
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.10
Nodes (4): main(), SAM, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 14 - "pytest"
Cohesion: 0.09
Nodes (8): test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises(), test_remove_subset_missing_raises(), test_resolve_cases_idx_conflict_raises(), test_resolve_cases_idx_unknown_subset_raises()

### Community 16 - "CellBlock"
Cohesion: 0.04
Nodes (20): merge_points(), read(), _decode(), read(), _check_order(), _hdf5_flavour(), CellBlock, _corner_ijk() (+12 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (25): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+17 more)

### Community 19 - "numpy.py"
Cohesion: 0.08
Nodes (33): detect_format(), read(), hex_face_corners(), read_control_keys(), test_primitive_variables_free_stream(), _bc(), _cgns_node(), _cgns_str() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "box_mesh"
Cohesion: 0.07
Nodes (40): face_geometry(), origin(), zone_faces(), solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables() (+32 more)

### Community 23 - "Mesh"
Cohesion: 0.05
Nodes (21): Census, _vec(), Mesh, cell_info(), _corner_range(), _hex_edges(), _row_boundary(), section_faces() (+13 more)

### Community 25 - "viewer.py"
Cohesion: 0.10
Nodes (6): _label_better(), launch(), _normalise_fields(), _normalise_node_fields(), _save_fields(), Viewer

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted(), mesh_for() (+16 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.06
Nodes (43): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, hex_face_grid(), first_node_fraction(), box_with_inner() (+35 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.15
Nodes (8): log(), run(), log(), run(), juntar_db(), read_db_CODA(), read_db(), db()

### Community 30 - "Weapons"
Cohesion: 0.09
Nodes (3): Weapons, cost(), unit()

### Community 31 - "PYLOMSets"
Cohesion: 0.05
Nodes (3): BaseSets, NUMPYFILESets, PYLOMSets

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.09
Nodes (15): _field(), HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), mesh_name_orders(), read_mesh(), _read_records() (+7 more)

### Community 33 - "FRODO"
Cohesion: 0.08
Nodes (22): FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls() (+14 more)

### Community 36 - "os"
Cohesion: 0.05
Nodes (7): symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), __getattr__()

### Community 38 - "Horses3DRing"
Cohesion: 0.09
Nodes (5): Horses3DRing, test_cases_must_be_defined(), test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 40 - "to_nodes"
Cohesion: 0.25
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 44 - "test_earendils_light.py"
Cohesion: 0.13
Nodes (8): _is_opaque(), _parameters(), _signature(), test_every_character_exposes_the_shortcut(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.20
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.18
Nodes (27): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped(), test_fsp_control() (+19 more)

### Community 49 - "pytest"
Cohesion: 0.10
Nodes (31): lagrange(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+23 more)

### Community 51 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 52 - "MonitorHandle"
Cohesion: 0.22
Nodes (3): launch(), MonitorHandle, test_launch_runs_the_server_in_its_own_process()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 57 - "cgns.py"
Cohesion: 0.09
Nodes (17): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+9 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "quality.py"
Cohesion: 0.10
Nodes (11): _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), _linear_jacobian(), _arc(), _edge_lengths() (+3 more)

### Community 63 - "_write_stage"
Cohesion: 0.16
Nodes (8): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_case(), _write_monitor(), _write_stage()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 74 - "build_gci_report.py"
Cohesion: 0.11
Nodes (11): thrust_model_A(), build(), build_cells(), code(), execute_notebook(), export_html(), main(), md() (+3 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.16
Nodes (9): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases() (+1 more)

### Community 84 - "CODASets"
Cohesion: 0.11
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 85 - "_name_index"
Cohesion: 0.29
Nodes (5): _collect(), _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.11
Nodes (11): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+3 more)

### Community 89 - "re"
Cohesion: 0.07
Nodes (18): _case_ci_file(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+10 more)

### Community 91 - "._normalise_cases_idx"
Cohesion: 0.29
Nodes (3): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises()

### Community 92 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.22
Nodes (7): make_mesh(), make_solver_repo(), repo(), src(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name()

### Community 96 - "test_legolas_locate.py"
Cohesion: 0.16
Nodes (5): Locate, _newton_hex(), _newton_trilinear(), read_actuator_points(), test_read_actuator_points()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 100 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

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

### Community 120 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 122 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 127 - "test_sam_gardener.py"
Cohesion: 0.60
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 143 - "test_horses3d_hsol.py"
Cohesion: 0.31
Nodes (5): gl_nodes(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **87 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `BaseReader`, `.create_final_tensor`, `Backpack`, `CODASingleSets`, `re`, `HDF5reader`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.121) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `BaseReader`, `os`, `test_rings_horses3d.py`, `test_horses2plt.py`, `test_round_trip_of_the_g_in_the_mesh_name`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 34 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 34 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `pattern_pocket_ant`, `pattern_pocket`, `HorsesLazyField`, `Weapons`, `.eval_formula`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._