# Graph Report - fellowship-of-the-ring  (2026-11-30)

## Corpus Check
- 113 files · ~237,461 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 253 files seen (23%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2968 nodes · 6378 edges · 168 communities (74 shown, 94 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 279 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8fe816a7`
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
- os
- ARAGORN
- numpy.py
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- quality.py
- pytest
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- box_mesh
- topology.py
- CellBlock
- viewer.py
- test_horses2plt.py
- LEGOLAS
- CaseRef
- .extract_inputs
- Weapons
- SAM
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- BaseRing
- BaseReader
- Horses3DRing
- Resolution
- Census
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
- DataFrame
- MonitorHandle
- legolas/generate_docs.py
- PYLOMReader
- ClusterPlotter
- gimli.py
- CODASingleReader
- Solution
- test_save_to_npy.py
- HDF5reader
- BaseClusterModel
- GANDALF
- _write_stage
- LazyRegistry
- DifferentialOperators
- DictVisualizer
- Quality
- .create_final_tensor
- CODASingleStats
- _select_model_worker
- main
- FilenamePattern
- build_gci_report.py
- FotR/__init__.py
- GIMLI
- server
- frodo_sam/generate_docs.py
- _Shortcut
- test_coda_residuals_consistency.py
- HorsesLazyField
- _LazyModule
- CODASets
- test_earendils_light.py
- rings/horses3d.py
- CODAReader
- re
- .surface_derivative
- test_sam_backpack_fixes.py
- test_sam_gardener.py
- solver_tools/__init__.py
- _Handler
- test_legolas_locate.py
- rings/base.py
- Viewer
- read_header
- GmshCase
- test_coda_monitor.py
- types
- test_sam_greengauss.py
- Viewer
- subprocess
- _dedent
- test_ragged_bookkeeping_column_is_dropped_with_a_warning
- coda_monitor.py
- _registry_entries
- .restart_stalled_cases
- Mesh
- _install_stub_modules
- _centroids_from_conec
- .fit
- marino2024_casos.py
- _name_index
- gci_root
- ._static
- test_extract_inputs_is_atomic_per_case
- test_richardson_recovers_a_known_order
- make_mesh
- test_sam_hdf5reader.py
- read_stats
- test_sets_imports_without_pylom
- ._monitor_folders
- flow_horses3d.py
- flow_pylom.py
- _FakeReader
- _fake_sbatch
- test_fsp_report_and_load_campaign
- merge_points
- primitive_variables

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 100 edges
2. `FRODO` - 81 edges
3. `Horses3DReader` - 70 edges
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

## Communities (168 total, 94 thin omitted)

### Community 0 - "test_horses3d_hsol.py"
Cohesion: 0.15
Nodes (18): find_solutions(), element_coords(), fortran_to_reader(), gl_nodes(), linear_q(), test_find_solutions(), test_gradient_count_deduced_when_not_five(), test_gradients_and_sensor() (+10 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.05
Nodes (24): test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code(), test_create_jset_concatenates_blocks_of_different_height(), test_create_jset_drops_variables_missing_in_some_case() (+16 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.12
Nodes (17): _assert_skipped_untouched(), case(), _FakeDB, _forbid_slurm(), _make_case(), on_flexo(), _snapshot(), test_dry_run_changes_nothing() (+9 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 9 - "numpy.py"
Cohesion: 0.11
Nodes (22): first_node_fraction(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed(), test_report_and_fields(), test_show_ships_fields_to_the_server_process(), test_sizes_of_a_cube_and_a_stretched_box() (+14 more)

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "quality.py"
Cohesion: 0.10
Nodes (10): _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian(), lagrange(), _linear_jacobian(), _arc(), _edge_lengths() (+2 more)

### Community 14 - "pytest"
Cohesion: 0.06
Nodes (12): reader(), test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+4 more)

### Community 16 - "CellBlock"
Cohesion: 0.05
Nodes (27): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+19 more)

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (14): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_find_logs_sorts_by_job_id(), test_finished_and_limit() (+6 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.15
Nodes (21): CODASingleRing, _cases(), _ring(), _sources(), test_coda_generate_folders_placeholders(), test_coda_missing_mesh_raises(), test_coda_skip_keeps_folder_for_assign(), test_compute_param_formula_and_rejection() (+13 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "box_mesh"
Cohesion: 0.08
Nodes (36): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+28 more)

### Community 23 - "topology.py"
Cohesion: 0.08
Nodes (13): cell_info(), _row_boundary(), all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys() (+5 more)

### Community 24 - "CellBlock"
Cohesion: 0.10
Nodes (10): _newton_trilinear(), read_actuator_points(), CellBlock, bulged_pair(), mapping(), test_horses3d_ad_loses_a_point_between_chord_and_arc(), test_points_in_a_curved_box(), test_points_in_tetrahedra() (+2 more)

### Community 25 - "viewer.py"
Cohesion: 0.21
Nodes (4): _label_better(), _normalise_fields(), _normalise_node_fields(), _save_fields()

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (25): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+17 more)

### Community 27 - "LEGOLAS"
Cohesion: 0.09
Nodes (28): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, box_with_inner(), files(), _levels() (+20 more)

### Community 29 - ".extract_inputs"
Cohesion: 0.13
Nodes (7): log(), run(), log(), run(), juntar_db(), read_db_CODA(), db()

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 31 - "SAM"
Cohesion: 0.05
Nodes (6): SAM, BaseSets, NUMPYFILESets, PYLOMSets, is_loaded(), lazy_module()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (18): _field(), HorsesLayout, is_finished(), _layout_from_size(), read_mesh(), _read_records(), read_solution(), _record_bytes() (+10 more)

### Community 33 - "FRODO"
Cohesion: 0.06
Nodes (24): read_db(), FRODO, test_connectivity_is_consistent_with_the_stored_geometry(), test_create_jset_accepts_a_1d_aux(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases() (+16 more)

### Community 35 - "ViewerServer"
Cohesion: 0.06
Nodes (4): pack(), zone_list(), _Handler, ViewerServer

### Community 42 - "Backpack"
Cohesion: 0.10
Nodes (4): Backpack, _binop(), _resolve_callable(), _to_value()

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (7): _doc(), _is_opaque(), _parameters(), _signature(), _where(), test_opaque_detection_ignores_self(), test_signature_drops_self()

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.20
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.15
Nodes (31): _generate(), _keys(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_controls_lose_comments_but_keep_blocks(), test_existing_folders_are_skipped(), test_fsp_control() (+23 more)

### Community 49 - "pytest"
Cohesion: 0.10
Nodes (31): test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+23 more)

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 56 - "gimli.py"
Cohesion: 0.15
Nodes (4): ClusterDataset, ClusterMetrics, register_model(), _resolve_scaler()

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.09
Nodes (25): _FakeDB, _make_group(), sets_obj(), test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered() (+17 more)

### Community 62 - "GANDALF"
Cohesion: 0.10
Nodes (3): main(), GANDALF, test_facade_delegates_and_blocks_backpack()

### Community 63 - "_write_stage"
Cohesion: 0.16
Nodes (8): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), _write_case(), _write_monitor(), _write_stage()

### Community 66 - "DictVisualizer"
Cohesion: 0.17
Nodes (3): DictVisualizer, to_graph(), build()

### Community 67 - "Quality"
Cohesion: 0.12
Nodes (3): _angles(), Quality, worst_cells()

### Community 72 - "main"
Cohesion: 0.20
Nodes (3): _load_fields(), main(), _solution_info()

### Community 73 - "FilenamePattern"
Cohesion: 0.05
Nodes (4): pattern_pocket, pattern_pocket_ant, FilenamePattern, FilenamePattern

### Community 74 - "build_gci_report.py"
Cohesion: 0.24
Nodes (9): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+1 more)

### Community 75 - "FotR/__init__.py"
Cohesion: 0.14
Nodes (3): symlog(), __getattr__(), __getattr__()

### Community 77 - "server"
Cohesion: 0.25
Nodes (3): _FakeDB, _FakeReader, residuals()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 81 - "test_coda_residuals_consistency.py"
Cohesion: 0.19
Nodes (8): FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_plot_absolute_mode_finds_the_unsuffixed_columns(), test_plot_and_update_classify_the_same_cases(), _write_monitor()

### Community 84 - "CODASets"
Cohesion: 0.09
Nodes (10): CODASets, _compressed(), db(), _FakeDB, _StubReader, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty() (+2 more)

### Community 85 - "test_earendils_light.py"
Cohesion: 0.13
Nodes (8): EarendilsLight, test_help_returns_the_text_it_prints(), test_live_falls_back_to_the_index_when_the_chain_lacks_it(), test_live_follows_the_declared_order(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.10
Nodes (12): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _quoted(), _read_mesh_info(), _referenced_zones() (+4 more)

### Community 89 - "re"
Cohesion: 0.11
Nodes (12): _case_ci_file(), _current_slurm_cluster(), _patch_line(), _restart_script_text(), _sbatch(), _script_from_sh(), _set_sbatch_option(), _slurm_active_workdirs() (+4 more)

### Community 91 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 92 - "test_sam_gardener.py"
Cohesion: 0.60
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 100 - "rings/base.py"
Cohesion: 0.17
Nodes (3): CODARing, _replace_mesh_placeholder(), _resolve_update_value()

### Community 102 - "read_header"
Cohesion: 0.18
Nodes (5): HorsesHeader, read_header(), test_header_fields(), test_header_name_padded_with_spaces(), test_not_a_horses_file()

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.14
Nodes (24): _criteria(), _get(), log_text(), read_log(), server(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log() (+16 more)

### Community 108 - "test_sam_greengauss.py"
Cohesion: 0.38
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 110 - "subprocess"
Cohesion: 0.14
Nodes (7): launch(), _slurm_node_cpus(), launch(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_import_needs_numpy_only(), test_import_is_light()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 112 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - ".restart_stalled_cases"
Cohesion: 0.20
Nodes (3): _output_stage(), test_apply_restarts_the_case(), test_output_stage_matches_reader_rule()

### Community 116 - "Mesh"
Cohesion: 0.08
Nodes (12): read(), _decode(), read(), Mesh, _corner_range(), face_geometry(), origin(), section_faces() (+4 more)

### Community 118 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 126 - "marino2024_casos.py"
Cohesion: 0.57
Nodes (5): case_dir(), generate(), root(), state(), submit()

### Community 127 - "_name_index"
Cohesion: 0.29
Nodes (5): _collect(), _name_index(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite()

### Community 133 - "gci_root"
Cohesion: 0.40
Nodes (3): gci_root(), _grid(), _write_monitor()

### Community 140 - "make_mesh"
Cohesion: 0.33
Nodes (4): make_mesh(), make_solver_repo(), repo(), src()

### Community 142 - "test_sam_hdf5reader.py"
Cohesion: 0.33
Nodes (3): h5file(), test_missing_file(), test_text_and_numeric_datasets()

### Community 143 - "read_stats"
Cohesion: 0.24
Nodes (6): IncompleteFileError, read_stats(), _stats_arrays(), test_read_stats_layout_and_values(), test_read_stats_refuses_other_files(), write_stats_file()

### Community 146 - "._monitor_folders"
Cohesion: 0.40
Nodes (3): test_case_selection_errors(), test_case_without_folder_is_skipped_with_a_warning(), test_cases_by_subset_and_query()

### Community 151 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

## Knowledge Gaps
- **94 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `SAM` to `FRODO`, `Horses3DReader`, `DictVisualizer`, `rings/base.py`, `BaseReader`, `BaseRing`, `os`, `DifferentialOperators`, `.create_final_tensor`, `Backpack`, `FotR/__init__.py`, `re`, `HDF5reader`, `Weapons`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_horses3d_hsol.py` be split into smaller, more focused modules?**
  _Cohesion score 0.1477832512315271 - nodes in this community are weakly interconnected._
- **Why does `FRODO` connect `FRODO` to `LazyRegistry`, `re`, `test_coda_single_sets.py`, `test_merge_datasets.py`, `os`, `test_extract_inputs_is_atomic_per_case`, `FotR/__init__.py`, `test_ragged_bookkeeping_column_is_dropped_with_a_warning`, `_write_stage`, `flow_horses3d.py`, `flow_pylom.py`, `test_earendils_light.py`, `_centroids_from_conec`, `.__init__`, `.extract_inputs`, `marino2024_casos.py`, `SAM`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Are the 35 inferred relationships involving `FRODO` (e.g. with `state()` and `SAM`) actually correct?**
  _`FRODO` has 35 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05240549828178694 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `FilenamePattern`, `HorsesLazyField`, `UnstructuredGrid`, `Weapons`, `SAM`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._