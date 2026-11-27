# Graph Report - fellowship-of-the-ring  (2026-11-27)

## Corpus Check
- 107 files · ~231,586 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 246 files seen (24%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2875 nodes · 6191 edges · 161 communities (69 shown, 92 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 268 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bb45be9b`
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
- SAM
- ARAGORN
- FilenamePattern
- CODAStats
- CODASets
- test_numpy_reader.py
- Mesh
- test_coda_subsets.py
- CodaLog
- numpy.py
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
- CellBlock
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
- cgns.py
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- test_horses3d.py
- types
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- .do_GET
- _make_mesh
- .create_final_tensor
- .extract_inputs
- _select_model_worker
- .to_tecplot
- pattern_pocket_ant
- viewer.py
- earendils_light.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- CODASingleStats
- _Shortcut
- HorsesLazyField
- _LazyModule
- test_coda_wall_integrals.py
- test_earendils_light.py
- _rewrite_control
- CODAReader
- .restart_stalled_cases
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
- pack
- BaseStats
- marino2024_casos.py
- main
- Horses3DSets
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- pattern_pocket
- _registry_entries
- _strip_comment
- _restart_script_text
- select_files
- _fake_sbatch
- gci_root
- .eval_formula
- ._parse_control_file
- ._infer_geometric_g
- _make_basic_dataset
- test_richardson_recovers_a_known_order
- _collect
- to_nodes
- test_sets_imports_without_pylom
- _finite_range
- read_stats
- control_text
- mesh_for
- stage
- test_save_to_npy_round_trips_through_the_numpy_reader
- test_import_needs_numpy_only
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
2. `FRODO` - 72 edges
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

## Communities (161 total, 92 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (20): read_solution(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor(), test_header_name_padded_with_spaces() (+12 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.14
Nodes (5): Horses3DReader, test_define_and_resolve_subset(), test_subset_and_explicit_cases_idx_conflict(), test_subset_refers_to_physical_cases_not_p(), test_subset_with_unknown_case_idx_raises()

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
Nodes (8): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "SAM"
Cohesion: 0.09
Nodes (7): _current_slurm_cluster(), _sbatch(), SAM, BaseSets, NUMPYFILESets, is_loaded(), lazy_module()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "Mesh"
Cohesion: 0.04
Nodes (24): Census, _vec(), merge_points(), read(), Mesh, cell_info(), _corner_range(), face_geometry() (+16 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.06
Nodes (12): reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+4 more)

### Community 16 - "numpy.py"
Cohesion: 0.06
Nodes (31): read_actuator_points(), _corner_ijk(), detect_hex_order(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index() (+23 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.06
Nodes (25): GANDALF, CODASingleRing, _cases(), _ring(), _sources(), test_add_param_guards(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises() (+17 more)

### Community 19 - "test_legolas_io.py"
Cohesion: 0.08
Nodes (27): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _grid() (+19 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "test_legolas_solution.py"
Cohesion: 0.08
Nodes (37): zone_faces(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+29 more)

### Community 24 - "test_legolas_census.py"
Cohesion: 0.11
Nodes (23): read_control_bcs(), read_ini_bcs(), _strip(), box_with_inner(), files(), _levels(), _need(), test_check_bcs_clean_case() (+15 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.16
Nodes (8): case(), fake_binary(), _q(), _sets(), test_dry_run_plans_without_writing(), test_errors(), test_local_run_converts_into_post(), test_sbatch_submission()

### Community 27 - "CellBlock"
Cohesion: 0.07
Nodes (21): _decode(), read(), Boundary, CellBlock, first_node_fraction(), test_compare_renumbered_and_other_order(), test_watertight_flags_cells_touching_along_an_edge(), test_points_in_tetrahedra() (+13 more)

### Community 28 - "gci_running"
Cohesion: 0.20
Nodes (7): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), _write_case(), _write_monitor(), _write_stage()

### Community 29 - ".extract_inputs"
Cohesion: 0.10
Nodes (12): log(), run(), log(), run(), log(), run(), log(), run() (+4 more)

### Community 30 - "Weapons"
Cohesion: 0.10
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.12
Nodes (10): _field(), HorsesLayout, IncompleteFileError, _layout_from_size(), read_mesh(), _read_records(), _record_bytes(), _sample_matches() (+2 more)

### Community 33 - "FRODO"
Cohesion: 0.07
Nodes (21): FRODO, _centroids_from_conec(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry() (+13 more)

### Community 36 - "os"
Cohesion: 0.05
Nodes (9): main(), symlog(), BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), __getattr__() (+1 more)

### Community 38 - "Horses3DRing"
Cohesion: 0.07
Nodes (8): Horses3DRing, _quoted(), _read_mesh_info(), is_finished(), test_fsp_report_and_load_campaign(), test_submit_cases_in_a_new_session(), _uniform(), _write_hsol()

### Community 39 - "numpy.py"
Cohesion: 0.05
Nodes (11): _angles(), _corner_triples(), _edges(), _linear_jacobian(), Quality, worst_cells(), _arc(), _edge_lengths() (+3 more)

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
Cohesion: 0.18
Nodes (27): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped() (+19 more)

### Community 49 - "pytest"
Cohesion: 0.11
Nodes (31): LEGOLAS, curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+23 more)

### Community 51 - "CODASingleReader"
Cohesion: 0.07
Nodes (3): CODASingleReader, test_extract_inputs_is_atomic_per_case(), test_parse_requires_df_cases()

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
Cohesion: 0.09
Nodes (24): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+16 more)

### Community 62 - "test_horses3d.py"
Cohesion: 0.19
Nodes (13): test_case_idx_assigned_per_case_not_per_p(), test_case_without_control_raises_in_strict_mode(), test_case_without_control_warns_in_non_strict_mode(), test_cases_with_different_p_sets_are_independent(), test_control_associated_with_correct_solution(), test_df_state_has_list_valued_p_available_not_fixed_columns(), test_df_state_pools_consistent_params_across_p(), test_discovers_all_cases() (+5 more)

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 68 - "_make_mesh"
Cohesion: 0.22
Nodes (17): _make_mesh(), _one_case(), test_df_state_drops_param_that_disagrees_across_p(), test_g_in_name_disagreeing_with_ngeo_raises_strict(), test_geometric_g_from_ngeo_when_name_has_none(), test_geometric_g_left_none_when_pattern_absent(), test_incompatible_mesh_between_controls_raises_strict(), test_missing_cases_metadata_does_not_block_discovery() (+9 more)

### Community 70 - ".extract_inputs"
Cohesion: 0.16
Nodes (6): test_extract_inputs_builds_codalike_group(), test_extract_inputs_flcc_uses_design_vars_only(), test_extract_outputs_header_lazy_after_inputs(), test_extract_outputs_refuses_unfinished_solutions(), test_extract_outputs_rejects_mixed_p(), test_extract_outputs_requires_extract_inputs_first()

### Community 72 - ".to_tecplot"
Cohesion: 0.19
Nodes (6): control_flag(), count_columns(), default_variables(), estimate_bytes(), is_converted(), test_small_helpers()

### Community 74 - "viewer.py"
Cohesion: 0.06
Nodes (20): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+12 more)

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "test_coda_wall_integrals.py"
Cohesion: 0.19
Nodes (7): db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), _write_wall()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.12
Nodes (8): _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order()

### Community 87 - "_rewrite_control"
Cohesion: 0.18
Nodes (6): _block_key(), _control_keys(), _fmt(), _norm_key(), _rewrite_control(), test_rewrite_control_keeps_quoted_bang_and_adds_missing_keys()

### Community 89 - ".restart_stalled_cases"
Cohesion: 0.12
Nodes (7): _output_stage(), _script_from_sh(), _set_sbatch_option(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 91 - "read_header"
Cohesion: 0.15
Nodes (6): find_solutions(), HorsesHeader, read_header(), test_find_solutions(), test_header_fields(), test_not_a_horses_file()

### Community 92 - "test_round_trip_of_the_g_in_the_mesh_name"
Cohesion: 0.22
Nodes (7): make_mesh(), make_solver_repo(), repo(), src(), test_mesh_name_must_carry_ngeo(), test_ring_refuses_a_mesh_name_without_one_g(), test_round_trip_of_the_g_in_the_mesh_name()

### Community 96 - "Locate"
Cohesion: 0.21
Nodes (3): Locate, _newton_hex(), _newton_trilinear()

### Community 97 - "EarendilsLight"
Cohesion: 0.14
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.15
Nodes (23): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+15 more)

### Community 108 - "marino2024_casos.py"
Cohesion: 0.36
Nodes (6): case_dir(), generate(), root(), state(), submit(), thrust_model_A()

### Community 109 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 120 - "_strip_comment"
Cohesion: 0.29
Nodes (3): _defined_zones(), _referenced_zones(), _strip_comment()

### Community 122 - "_restart_script_text"
Cohesion: 0.33
Nodes (4): _patch_line(), _restart_script_text(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name()

### Community 123 - "select_files"
Cohesion: 0.33
Nodes (3): read_header_info(), select_files(), test_select_files_by_kind_and_completeness()

### Community 124 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 125 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 126 - ".eval_formula"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 139 - "to_nodes"
Cohesion: 0.17
Nodes (6): primitive_variables(), to_nodes(), test_mesh_and_solution_agree_node_by_node(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 143 - "read_stats"
Cohesion: 0.32
Nodes (6): read_stats(), _selection(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

## Knowledge Gaps
- **92 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `FRODO`, `DictVisualizer`, `DifferentialOperators`, `os`, `.create_final_tensor`, `EarendilsLight`, `Backpack`, `CODAResiduals`, `CODASingleSets`, `NUMPYFILEReader`, `HDF5reader`, `Weapons`, `PYLOMSets`?**
  _High betweenness centrality (0.152) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.1368421052631579 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `SAM`, `pattern_pocket_ant`, `.GMM`, `HorsesLazyField`, `pattern_pocket`, `.eval_formula`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `gandalf/generate_docs.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10483870967741936 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `LazyRegistry`, `EarendilsLight`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `os`, `SAM`, `BaseStats`, `marino2024_casos.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `CODASingleReader`, `test_save_to_npy_round_trips_through_the_numpy_reader`, `.__init__`, `.extract_inputs`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._