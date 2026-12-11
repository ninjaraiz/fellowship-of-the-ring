# Graph Report - fellowship-of-the-ring  (2026-12-11)

## Corpus Check
- 117 files · ~239,126 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 58 file(s) not represented in the graph (top: (none) 28, .geo 12, .msh 8)
- WARNING: 58 of 258 files seen (22%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 2993 nodes · 6531 edges · 144 communities (70 shown, 74 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 303 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fcc2395c`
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
- Mesh
- CODAStats
- _vtk_to_pylom_eltype
- test_numpy_reader.py
- topology.py
- test_coda_subsets.py
- CodaLog
- CellBlock
- test_coda_monitor.py
- test_rings_gandalf.py
- numpy.py
- Convert
- CODASingleSets
- scene.py
- PYLOMReader
- LEGOLAS
- .extract_inputs
- test_horses2plt.py
- ._prepare_restart
- test_coda_single.py
- numpy.py
- Weapons
- BaseSets
- solver_tools/horses3d.py
- FRODO
- XFoilCase
- ViewerServer
- test_coda_residuals_consistency.py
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
- test_horses3d_hsol.py
- ndarray
- hex_face_grid
- MonitorHandle
- legolas/generate_docs.py
- ClusterPlotter
- .prepare
- cgns.py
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
- Census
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
- FotR/__init__.py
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
- test_legolas_quality.py
- marino2024_casos.py
- BaseStats
- flow_coda.py
- GmshCase
- test_coda_monitor.py
- coda_monitor.py
- _vtk_to_pylom_eltype
- test_pylom_fixes.py
- _StubReader
- flow_pylom.py
- _dedent
- merge_points
- .GMM
- _registry_entries
- test_fsp_report_and_load_campaign
- _FakeDB
- register_model
- .stage_difference_stats_variable
- _stage_label
- test_sam_backpack_fixes.py
- os
- test_sam_greengauss.py
- is_loaded
- ViewerHandle
- pytest
- _fake_sbatch
- test_sam_gardener.py
- .save_to_h5
- .load
- types
- test_richardson_recovers_a_known_order
- box_mesh

## God Nodes (most connected - your core abstractions)
1. `LEGOLAS` - 101 edges
2. `FRODO` - 84 edges
3. `Horses3DReader` - 70 edges
4. `Mesh` - 67 edges
5. `box_mesh()` - 55 edges
6. `CellBlock` - 45 edges
7. `SAM` - 42 edges
8. `CODAResiduals` - 38 edges
9. `CODASets` - 31 edges
10. `_generate()` - 31 edges

## Surprising Connections (you probably didn't know these)
- `key()` --indirect_call--> `case_dir()`  [INFERRED]
  FotR/solver_tools/coda_log.py → examples/horses3d/marino2024_casos.py
- `test_plot_state_calculation_is_gone()` --uses--> `CODAResiduals`  [INFERRED]
  FotR/tests/test_coda_residuals_consistency.py → FotR/characters/residuals/coda.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_coda.py → FotR/characters/frodo.py
- `run()` --calls--> `FRODO`  [EXTRACTED]
  doc/frodo_sam/flows/flow_pylom.py → FotR/characters/frodo.py
- `read_db_CODA()` --calls--> `FRODO`  [EXTRACTED]
  examples/dataset_TIFON_merge.py → FotR/characters/frodo.py

## Import Cycles
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/__init__.py`
- 2-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/__init__.py`
- 3-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/convert.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 4-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/census.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/locate.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`
- 5-file cycle: `FotR/characters/legolas/__init__.py -> FotR/characters/legolas/solution.py -> FotR/characters/legolas/quality.py -> FotR/characters/legolas/topology.py -> FotR/characters/legolas/mesh.py -> FotR/characters/legolas/__init__.py`

## Communities (144 total, 74 thin omitted)

### Community 0 - "read_solution"
Cohesion: 0.13
Nodes (15): _field(), read_mesh(), _read_records(), read_solution(), to_nodes(), fortran_to_reader(), test_gradients_and_sensor(), test_layout_reused_between_selections() (+7 more)

### Community 1 - "Horses3DReader"
Cohesion: 0.05
Nodes (46): Horses3DReader, _to_float(), _to_int(), basic_dataset(), _make_basic_dataset(), _make_mesh(), _one_case(), test_case_idx_assigned_per_case_not_per_p() (+38 more)

### Community 2 - "gandalf/generate_docs.py"
Cohesion: 0.10
Nodes (16): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _google_split(), main() (+8 more)

### Community 3 - "test_coda_single_sets.py"
Cohesion: 0.04
Nodes (27): gci_root(), _grid(), test_case_ref_rereads_when_nothing_is_materialised(), test_compute_var_broadcasts_a_scalar_expression(), test_compute_var_can_use_design_variables(), test_compute_var_evaluates_per_case(), test_compute_var_refuses_to_overwrite_silently(), test_compute_var_rejects_arbitrary_code() (+19 more)

### Community 4 - "test_merge_datasets.py"
Cohesion: 0.08
Nodes (30): fusionar_y_exportar(), FakeFRODO, _FakeResiduals, _FakeSets, _install_stub_modules(), _load_frodo(), _make_df_state(), _make_group() (+22 more)

### Community 5 - "test_coda_restart.py"
Cohesion: 0.09
Nodes (21): _output_stage(), _assert_skipped_untouched(), case(), _FakeDB, _FakeReader, _forbid_slurm(), _make_case(), on_flexo() (+13 more)

### Community 6 - "MonitorServer"
Cohesion: 0.11
Nodes (5): main(), MonitorServer, test_a_taken_port_moves_to_the_next(), test_idle_server_stops_by_itself(), test_no_case_is_an_error()

### Community 7 - "os"
Cohesion: 0.10
Nodes (5): SAM, BaseSets, NUMPYFILESets, lazy_module(), mesh_name_orders()

### Community 8 - "ARAGORN"
Cohesion: 0.07
Nodes (3): ARAGORN, preexec(), RunResult

### Community 11 - "_vtk_to_pylom_eltype"
Cohesion: 0.12
Nodes (8): CODASets, db(), _FakeDB, test_plot_wall_integrals_all_vars_and_band(), test_plot_wall_integrals_missing_files_warn(), test_plot_wall_integrals_rejects_all_and_empty(), test_plot_wall_integrals_saves_per_variable(), _write_wall()

### Community 12 - "test_numpy_reader.py"
Cohesion: 0.07
Nodes (30): NUMPYReader, _install_stub_modules(), _make_group_dict(), _make_reader(), test_define_subset_basic(), test_define_subset_duplicate_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises() (+22 more)

### Community 13 - "topology.py"
Cohesion: 0.11
Nodes (11): section_faces(), all_faces(), coincident_labels(), exterior_faces(), face_area(), face_index(), face_keys(), group_keys() (+3 more)

### Community 14 - "test_coda_subsets.py"
Cohesion: 0.07
Nodes (11): test_base_normalise_cases_idx_all(), test_base_normalise_cases_idx_invalid_string_raises(), test_base_normalise_cases_idx_out_of_range_raises(), test_define_subset_duplicate_name_raises(), test_define_subset_empty_name_raises(), test_define_subset_empty_selection_raises(), test_define_subset_out_of_range_raises(), test_get_subset_missing_raises() (+3 more)

### Community 15 - "CodaLog"
Cohesion: 0.09
Nodes (4): CodaLog, _finite(), test_incremental_reads_match_a_full_read(), test_partial_line_waits_for_its_newline()

### Community 17 - "test_coda_monitor.py"
Cohesion: 0.12
Nodes (16): CodaCase, find_logs(), make_case(), _read_dat(), _status(), test_average_rate_from_the_date_lines(), test_diverged_cancelled_and_error(), test_finished_and_limit() (+8 more)

### Community 18 - "test_rings_gandalf.py"
Cohesion: 0.05
Nodes (33): main(), case_dir(), generate(), root(), state(), submit(), GANDALF, CODASingleRing (+25 more)

### Community 19 - "numpy.py"
Cohesion: 0.07
Nodes (33): _check_order(), detect_format(), _hdf5_flavour(), read(), tensor_monotonic(), read_control_keys(), _bc(), _cgns_node() (+25 more)

### Community 20 - "Convert"
Cohesion: 0.10
Nodes (6): Convert, _orient_linear(), _sub_hexes(), _vtk_type(), write_vtu(), array()

### Community 22 - "scene.py"
Cohesion: 0.13
Nodes (12): cell_info(), face_geometry(), _hex_edges(), origin(), _row_boundary(), _tris_per_face(), zone_faces(), zone_list() (+4 more)

### Community 24 - "LEGOLAS"
Cohesion: 0.09
Nodes (28): read_control_bcs(), read_ini_bcs(), _strip(), LEGOLAS, Boundary, box_with_inner(), files(), _levels() (+20 more)

### Community 25 - ".extract_inputs"
Cohesion: 0.11
Nodes (15): db(), test_save_to_npy_round_trips_through_the_numpy_reader(), test_create_jset_accepts_a_1d_aux(), test_extract_inputs_does_not_wipe_previously_read_vars(), test_extract_inputs_keeps_per_case_geometry(), test_extract_outputs_accepts_a_subset_of_the_extracted_cases(), test_extract_outputs_accumulates_across_calls(), test_extract_outputs_marks_cases_without_the_stage() (+7 more)

### Community 26 - "test_horses2plt.py"
Cohesion: 0.05
Nodes (24): Horses3DSets, _slurm_cluster(), control_flag(), control_text(), count_columns(), default_variables(), estimate_bytes(), is_converted() (+16 more)

### Community 27 - "._prepare_restart"
Cohesion: 0.14
Nodes (8): _patch_line(), _restart_script_text(), _script_from_sh(), _set_sbatch_option(), test_patch_line_ignores_indented_lines(), test_restart_script_text_reads_ci_name(), test_script_from_sh_ignores_commented_lines(), test_set_sbatch_option_ignores_comments_and_longer_options()

### Community 28 - "test_coda_single.py"
Cohesion: 0.08
Nodes (16): gci_root(), gci_running(), mixed_cell_root(), _quad_row_grid(), test_coda_extract_outputs_follows_the_cases_of_extract_inputs(), test_connectivity_is_consistent_with_the_stored_geometry(), test_df_state_is_ordered_by_case_idx(), test_extract_inputs_is_atomic_per_case() (+8 more)

### Community 29 - "numpy.py"
Cohesion: 0.09
Nodes (24): detect_hex_order(), _trilinear_inverse(), first_node_fraction(), _corner_range(), test_directional_size_follows_curved_edges(), test_fields_reach_the_viewer(), test_first_node_fraction(), test_prism_stack_is_followed() (+16 more)

### Community 30 - "Weapons"
Cohesion: 0.08
Nodes (3): Weapons, cost(), unit()

### Community 32 - "solver_tools/horses3d.py"
Cohesion: 0.11
Nodes (10): HorsesLayout, IncompleteFileError, is_finished(), _layout_from_size(), read_stats(), _record_bytes(), _sample_matches(), scan() (+2 more)

### Community 33 - "FRODO"
Cohesion: 0.09
Nodes (7): log(), run(), log(), run(), FRODO, test_mesh_map_keys_in_another_form_are_joined_by_value(), test_unjoinable_folder_does_not_break_final_residuals()

### Community 35 - "ViewerServer"
Cohesion: 0.07
Nodes (5): pack(), _load_fields(), main(), _solution_info(), ViewerServer

### Community 36 - "test_coda_residuals_consistency.py"
Cohesion: 0.10
Nodes (14): case_ci_file(), FakeDB, make_case(), res(), _starred(), test_ci_file_follows_the_run_script(), test_integrals_use_one_stage_only(), test_plot_absolute_mode_finds_the_unsuffixed_columns() (+6 more)

### Community 39 - "Resolution"
Cohesion: 0.05
Nodes (25): _newton_hex(), _newton_trilinear(), read_actuator_points(), _angles(), _corner_triples(), _edges(), gauss_lobatto(), _hex_jacobian() (+17 more)

### Community 44 - "earendils_light.py"
Cohesion: 0.13
Nodes (9): _doc(), _is_opaque(), _load(), _parameters(), _signature(), _where(), test_every_character_exposes_the_shortcut(), test_opaque_detection_ignores_self() (+1 more)

### Community 45 - "_Fake"
Cohesion: 0.11
Nodes (6): db(), _Fake, _Reader, _ReaderWithShared, _Sets, test_live_skips_empty_slots()

### Community 46 - "CODAResiduals"
Cohesion: 0.14
Nodes (9): CODAResiduals, _FakeDB, _make_case(), test_plot_all_final_residuals_1d_legend_has_no_duplicates(), test_plot_all_final_residuals_1d_one_plot_per_stage(), test_plot_all_final_residuals_1d_saves_figure(), test_plot_all_final_residuals_1d_single_axes(), test_plot_all_final_residuals_no_columns_warns() (+1 more)

### Community 48 - "test_rings_horses3d.py"
Cohesion: 0.16
Nodes (32): _generate(), _keys(), make_mesh(), _ring(), test_a_real_boundary_left_out_is_an_error(), test_case_folders_and_controls(), test_cases_must_be_defined(), test_controls_lose_comments_but_keep_blocks() (+24 more)

### Community 49 - "test_horses3d_hsol.py"
Cohesion: 0.13
Nodes (17): read_header_info(), find_solutions(), element_coords(), gl_nodes(), linear_q(), _stats_arrays(), test_find_solutions(), test_gradient_count_deduced_when_not_five() (+9 more)

### Community 51 - "hex_face_grid"
Cohesion: 0.11
Nodes (7): _corner_ijk(), hex_corners(), hex_face_corners(), hex_face_grid(), quad_corners(), tensor_index(), test_face_grids_point_outward()

### Community 53 - "legolas/generate_docs.py"
Cohesion: 0.11
Nodes (18): _arg(), _class_cards(), _collect_classes(), _decorators(), _descriptor_methods(), _doc_info(), _formats(), _function_card() (+10 more)

### Community 57 - "cgns.py"
Cohesion: 0.05
Nodes (24): _add_boundaries(), _children(), _face_corner_check(), _label(), _merge_block(), _name(), read(), _section() (+16 more)

### Community 59 - "test_save_to_npy.py"
Cohesion: 0.10
Nodes (14): test_normalise_cases_idx_bad_string_raises(), test_normalise_cases_idx_bad_type_raises(), test_normalise_cases_idx_out_of_range_raises(), test_save_to_npy_case_idx_all(), test_save_to_npy_case_idx_list(), test_save_to_npy_case_idx_single_int(), test_save_to_npy_exports_aux_when_present(), test_save_to_npy_exports_vars() (+6 more)

### Community 62 - "rings/horses3d.py"
Cohesion: 0.06
Nodes (8): BaseRing, CODARing, _replace_mesh_placeholder(), _resolve_update_value(), __getattr__(), _df(), test_nothing_written_without_save_pictures(), test_single_string_groupby_and_pictures()

### Community 66 - "DictVisualizer"
Cohesion: 0.14
Nodes (6): index(), DictVisualizer, add(), place(), short(), build()

### Community 70 - "BaseReader"
Cohesion: 0.08
Nodes (3): BaseReader, NUMPYFILEReader, test_parse_requires_df_cases()

### Community 72 - "_centroids_from_conec"
Cohesion: 0.18
Nodes (6): _centroids_from_conec(), test_coda_change_order_coord_keeps_the_group_consistent(), test_coda_connectivity_is_consistent_with_the_stored_geometry(), test_coda_create_pylom_mesh_matches_the_stored_geometry(), test_coda_crop_bounding_box_keeps_padding_and_geometry(), test_save_to_npy_round_trip_keeps_geometry_and_can_be_saved_again()

### Community 74 - "viewer.py"
Cohesion: 0.09
Nodes (16): build(), build_cells(), code(), execute_notebook(), export_html(), main(), md(), pick() (+8 more)

### Community 77 - "server"
Cohesion: 0.22
Nodes (4): _FakeDB, _FakeReader, residuals(), server()

### Community 78 - "frodo_sam/generate_docs.py"
Cohesion: 0.11
Nodes (17): _arg(), _collect_classes(), _decorators(), _dedent(), _descriptor_methods(), _doc_info(), _formats(), main() (+9 more)

### Community 84 - "FotR/__init__.py"
Cohesion: 0.13
Nodes (5): juntar_db(), read_db_CODA(), read_db(), symlog(), __getattr__()

### Community 85 - "test_earendils_light.py"
Cohesion: 0.11
Nodes (9): _collect(), _name_index(), test_from_fotr_import_gives_the_class_whatever_was_imported_first(), test_importing_costs_no_third_party_module(), test_index_finds_names_across_the_package(), test_index_records_the_qualified_name(), test_index_skips_the_test_suite(), test_live_falls_back_to_the_index_when_the_chain_lacks_it() (+1 more)

### Community 86 - "test_ragged_bookkeeping_column_is_dropped_with_a_warning"
Cohesion: 0.27
Nodes (5): _rewrite_metadata(), test_ragged_bookkeeping_column_is_dropped_with_a_warning(), test_ragged_identity_column_is_rejected(), test_stale_folder_column_is_recovered_from_folder_fmt(), mutate()

### Community 87 - "rings/horses3d.py"
Cohesion: 0.13
Nodes (10): _block_key(), _control_keys(), _defined_zones(), _fmt(), _norm_key(), _read_mesh_info(), _referenced_zones(), _rewrite_control() (+2 more)

### Community 89 - ".restart_stalled_cases"
Cohesion: 0.17
Nodes (4): _current_slurm_cluster(), _sbatch(), _slurm_active_workdirs(), _slurm_node_cpus()

### Community 91 - "numpy.py"
Cohesion: 0.18
Nodes (5): HorsesHeader, read_header(), test_header_fields(), test_incomplete_file(), test_not_a_horses_file()

### Community 92 - "make_solver_repo"
Cohesion: 0.40
Nodes (3): make_solver_repo(), repo(), src()

### Community 97 - "EarendilsLight"
Cohesion: 0.12
Nodes (6): EarendilsLight, test_help_returns_the_text_it_prints(), test_overview_when_asked_for_nothing(), test_several_matches_are_all_listed(), test_static_lookup_renders_signature_and_docstring(), test_unknown_name_says_so_without_raising()

### Community 99 - "test_legolas_quality.py"
Cohesion: 0.16
Nodes (13): mapped_box(), one(), test_aspect_ratio_skewness_and_neighbours(), test_cube_is_ideal_at_every_order(), test_hexahedron_cut_from_a_regular_tetrahedron(), test_left_handed_blocks_are_turned_round(), test_non_affine_volume_is_exact(), test_regular_linear_cells_score_one() (+5 more)

### Community 104 - "test_coda_monitor.py"
Cohesion: 0.11
Nodes (23): _criteria(), _get(), log_text(), read_log(), stage_text(), test_a_file_that_shrinks_is_read_again(), test_case_rows_are_sent_once_and_reset_on_a_new_log(), test_case_selection_errors() (+15 more)

### Community 105 - "coda_monitor.py"
Cohesion: 0.17
Nodes (3): thrust_model_A(), _parse_date(), _py_signature()

### Community 111 - "_dedent"
Cohesion: 0.33
Nodes (3): _dedent(), _parse_entries(), _parse_google_entries()

### Community 114 - "_registry_entries"
Cohesion: 0.67
Nodes (3): _registry_entries(), entries_from_dict(), value_of()

### Community 115 - "test_fsp_report_and_load_campaign"
Cohesion: 0.50
Nodes (3): test_fsp_report_and_load_campaign(), _uniform(), _write_hsol()

### Community 117 - "_FakeDB"
Cohesion: 0.23
Nodes (11): _FakeDB, _make_group(), sets_obj(), test_save_to_npy_aux_with_case_axis_matches_case_idx(), test_save_to_npy_aux_without_case_axis_kept_unfiltered(), test_save_to_npy_case_order_consistent_across_structures(), test_save_to_npy_exports_multiple_aux_vars(), test_save_to_npy_missing_stage_in_vars_only_raises_keyerror() (+3 more)

### Community 125 - "test_sam_backpack_fixes.py"
Cohesion: 0.25
Nodes (3): test_eval_formula_knows_pi_and_np_constants(), test_filename_pattern_brace_template(), test_read_cfd_times_any_zone()

### Community 126 - "os"
Cohesion: 0.60
Nodes (3): _binop(), _resolve_callable(), _to_value()

### Community 127 - "test_sam_greengauss.py"
Cohesion: 0.32
Nodes (3): _grid(), test_gradient_follows_a_tilted_surface(), test_linear_field_is_exact_on_interior_cells()

### Community 135 - "pytest"
Cohesion: 0.13
Nodes (18): test_primitive_variables_free_stream(), curved_box(), test_ansa_g4_msh_becomes_the_cgns_mesh(), test_fix_order_drops_cached_results(), test_fix_order_undoes_a_permutation(), test_gmsh_quad_table_matches_the_reference_cube(), test_linear_kinds_are_oriented_for_vtk(), test_vtk_tables_match_vtk() (+10 more)

### Community 139 - "_fake_sbatch"
Cohesion: 0.33
Nodes (3): _fake_sbatch(), fake_run(), test_submit_cases_stops_the_chain_after_an_unfinished_order()

### Community 140 - "test_sam_gardener.py"
Cohesion: 0.47
Nodes (3): _data(), test_reduced_scores_use_the_output_column(), test_scored_tensor_accepts_numpy_and_any_sol()

### Community 143 - ".load"
Cohesion: 0.33
Nodes (4): primitive_variables(), test_primitive_variables_incompressible(), test_real_fan_selection_only(), test_real_sphere()

### Community 161 - "box_mesh"
Cohesion: 0.08
Nodes (34): solution_nodes(), box_mesh(), linear(), test_geometry_at_the_solution_nodes_is_the_solvers(), test_primitive_variables(), test_raw_fields_are_evaluated_at_the_mesh_nodes(), test_sample_evaluates_the_element_polynomial(), test_sample_needs_a_solution() (+26 more)

## Knowledge Gaps
- **74 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SAM` connect `os` to `Horses3DReader`, `pytest`, `_vtk_to_pylom_eltype`, `test_sam_gardener.py`, `CODASingleSets`, `numpy.py`, `Weapons`, `BaseSets`, `FRODO`, `test_coda_residuals_consistency.py`, `Backpack`, `HDF5reader`, `rings/horses3d.py`, `DifferentialOperators`, `DictVisualizer`, `.create_final_tensor`, `BaseReader`, `FotR/__init__.py`, `CODAReader`, `EarendilsLight`, `test_sam_backpack_fixes.py`, `test_sam_greengauss.py`?**
  _High betweenness centrality (0.179) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `LEGOLAS` (e.g. with `Census` and `Convert`) actually correct?**
  _`LEGOLAS` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `read_solution` be split into smaller, more focused modules?**
  _Cohesion score 0.13405797101449277 - nodes in this community are weakly interconnected._
- **Why does `Backpack` connect `Backpack` to `os`, `FilenamePattern`, `test_coda_residuals_consistency.py`, `HorsesLazyField`, `.GMM`, `os`?**
  _High betweenness centrality (0.075) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `FRODO` (e.g. with `SAM` and `EarendilsLight`) actually correct?**
  _`FRODO` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Horses3DReader` be split into smaller, more focused modules?**
  _Cohesion score 0.05154639175257732 - nodes in this community are weakly interconnected._
- **Why does `Horses3DReader` connect `Horses3DReader` to `test_rings_horses3d.py`, `test_horses2plt.py`, `BaseReader`, `os`?**
  _High betweenness centrality (0.051) - this node is a cross-community bridge._