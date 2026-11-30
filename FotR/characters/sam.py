"""
sam.py – Simulations & Analytics Module
========================================
The toolbox FRODO leans on, and the one place to look for computation
that is not tied to any particular simulation format.

Unlike :class:`~FotR.characters.frodo.FRODO`, ``SAM`` is **a static
namespace, never an instance**. It is never constructed: every entry
point is reached as ``SAM.<Area>.<function>(...)``, and almost all of
them are ``@staticmethod``. The only exception is
:class:`SAM.HDF5reader`, which is a real object because it holds an open
file path and its dataset index.

The six areas
-------------
Gardener
    Assemble and normalise the flat ``[coords | flight conditions | aux |
    outputs]`` tensors used to train surrogate models.
HDF5reader
    Thin ``h5py`` wrapper returning numpy arrays or torch tensors.
Backpack
    Files, meshes and parsers: filename-pattern inference, CODA monitor
    CSV/txt readers, PyVista connectivity helpers, HORSES3D mesh and
    ``.hsol`` readers, and a safe arithmetic-expression evaluator.
Weapons
    Point-cloud ordering, surface and finite-difference derivatives,
    Green-Gauss gradients, Gaussian-mixture clustering, and the
    mesh-to-mesh interpolation kernels used by ``sets``.
DifferentialOperators
    Gradient, Jacobian and divergence on scattered points via moving
    least squares.
DictVisualizer
    Inspect nested dictionaries (rich tree, pretty print, networkx
    graph). ``FRODO.summary_data`` is a one-line call into this area.

Import cost
-----------
The heavy dependencies are **deferred**: ``torch``, ``pyvista``, ``h5py``,
``matplotlib`` and ``seaborn`` are bound through :func:`FotR._lazy.lazy_module`
and only imported the first time a method actually touches them, while
``scikit-learn`` and ``scipy.spatial.Delaunay`` are imported inside the single
method that needs each. Importing this module therefore costs little more than
numpy and pandas; a call to :meth:`SAM.Weapons.GMM` is what pays for seaborn.

Two rules follow for anyone adding code here. Annotations are strings
(``from __future__ import annotations``), so a signature may name a deferred
module without triggering it when the ``def`` runs. And ``from library import
Name`` cannot be deferred by the proxy — the name is bound at import time — so
such an import belongs inside the function that uses it.

The test suite still stubs ``SAM`` out instead of importing it, and that
stubbing remains order-sensitive.

Who calls what
--------------
``Backpack`` and ``Weapons`` are the areas the rest of the package
depends on (readers and sets call them constantly). ``Gardener``,
``DifferentialOperators`` and ``HDF5reader`` are mostly called by user
code, downstream of a FRODO database.
"""

# Annotations stay strings (PEP 563) so that a signature mentioning a
# deferred module does not import it when the ``def`` runs.
from __future__ import annotations

import os
import re

import numpy as np
import pandas as pd
from typing import Literal, Optional, Union
from collections.abc import Iterable

from datetime import datetime

from .._lazy import lazy_module
from ..earendils_light import EarendilsLight
from dataclasses import dataclass, field

# ── Deferred heavy dependencies ─────────────────────────────────────────────
# Each of these costs between 0.1 s and 1.3 s to import and is needed by only
# a handful of the methods below, so they are imported on first use instead of
# on ``import FotR``. See ``FotR/_lazy.py``.
#
#   torch       12 methods (Gardener, Weapons, DifferentialOperators)
#   pyvista      6 methods (Backpack mesh helpers, Weapons)
#   h5py         6 methods (HDF5reader, Backpack)
#   matplotlib   3 methods (DictVisualizer, Gardener, Weapons.GMM)
#   seaborn      1 method  (Weapons.GMM)
torch     = lazy_module('torch')
h5py      = lazy_module('h5py')
pv        = lazy_module('pyvista')
plt       = lazy_module('matplotlib.pyplot')
mcolors   = lazy_module('matplotlib.colors')
mticker   = lazy_module('matplotlib.ticker')
sns       = lazy_module('seaborn')

# ``from scipy.spatial import Delaunay`` and ``from sklearn.preprocessing
# import StandardScaler`` cannot be deferred this way — the name is bound at
# import time — and each is used by exactly one method, so both are imported
# inside the method that needs them.

class SAM:
    """
    SAM – Simulations & Analytics Module
    ─────────────────────────────────────
    The steadfast companion to FRODO.

    SAM is a utility module designed to assist with machine-learning
    workflows, data transformation, and surrogate model preparation for
    CFD simulations and other engineering data pipelines.

    It is a **static namespace**: it is never instantiated, and every
    entry point is reached as ``SAM.<Area>.<function>(...)``. Only
    :class:`HDF5reader` is a real, instantiable object.

    Sub-modules
    -----------
    Gardener   – joint tensor assembly and normalisation for ML training.
    HDF5reader – thin HDF5 file reader (numpy / torch output).
    Backpack   – file utilities, mesh helpers, CSV/txt parsers.
    Weapons    – point-cloud sorting, surface derivatives, GMM clustering,
                 mesh-to-mesh interpolation.
    DifferentialOperators – gradient / Jacobian / divergence on scattered
                 points by moving least squares.
    DictVisualizer – rich / networkx / pprint helpers for nested dicts.

    Examples
    --------
    ::

        from FotR import SAM

        SAM.DictVisualizer.rich_tree(db.data_dict)
        files = SAM.Backpack.pattern_pocket.find_files(path, endswith='.vtu')
        grad  = SAM.DifferentialOperators.gradient(X, f)

    Six areas, several with nested classes, make a path easy to forget.
    ``some_light`` finds a name across the package without importing
    anything, and only then imports the module holding the match::

        SAM.some_light('find_files')      # where it lives, and its signature

    See Also
    --------
    FotR.characters.frodo.FRODO : the database coordinator SAM supports.
    FotR.earendils_light.EarendilsLight : what ``some_light`` resolves to.
    """

    light = EarendilsLight(__name__)

    some_light = light.shortcut()

    # =========================================================================
    # GARDENER
    # =========================================================================
    class Gardener:
        """
        Assemble and normalise flat training tensors from extracted data.

        Gardener turns the per-group arrays a FRODO database produces
        (coordinates, flight conditions, auxiliary features, solution
        variables) into the single 2-D table a surrogate model expects.
        The row layout is always::

            [x_coords | flight_conditions | aux_features | output_variables]

        with one row per ``(point, case)`` pair, so a group of ``n_points``
        nodes and ``n_cases`` cases yields ``n_points × n_cases`` rows.

        Every builder returns a dict carrying both the raw ``'tensor'``
        and its min-max normalised twin ``'scaled'``, together with the
        ``'mins'``/``'maxs'`` used. Passing those back as ``ref=`` is how
        several datasets are put on a common scale — which
        :meth:`concatenate_sets` relies on.

        Methods
        -------
        create_final_tensor
            The standard builder.
        create_final_tensor_scored
            Same, plus a per-row importance score.
        concatenate_sets
            Stack several built sets, reusing one set's normalisation.
        reduce_dataset_per_frequency
            Thin over-represented value ranges to rebalance a dataset.

        Notes
        -----
        Every method is a ``@staticmethod``; Gardener is never
        instantiated.
        """

        @staticmethod
        def create_final_tensor(
            tensor_ptos: Union[torch.Tensor, np.ndarray],
            tensor_flcc: Union[torch.Tensor, np.ndarray],
            tensors_out: list,
            tensors_aux: list = None,
            sol: Union[list, tuple, int, str] = 'all',
            idx_flcc: Union[list, tuple, str] = 'all',
            ref: Union[dict, None] = None,
            verbose: bool = False,
        ) -> dict:
            """
            Assemble mesh coordinates, flight conditions, auxiliary arrays and
            output variables into a single flat ML-ready tensor with optional
            min-max normalisation.

            The tensor layout per row is::

                [x_coords | flight_conditions | aux_features | output_variables]

            Each row corresponds to one (point, case) pair. The total number
            of rows is ``n_points × n_cases``.

            Parameters
            ----------
            tensor_ptos : array-like, shape (n_points, n_coord)
                Mesh node or cell-centroid coordinates.
            tensor_flcc : array-like, shape (n_cases, n_dvars)
                Design / flight condition variables (AoA, Mach, …).
            tensors_out : list of array-like
                Each element must be 2-D ``(n_points, n_cases)`` or 3-D
                ``(n_points, n_cases, n_outputs)``.  1-D arrays raise
                ``ValueError``.
            tensors_aux : list of array-like or None
                Auxiliary features.  Accepted shapes:
                * 1-D ``(n_points,)``  – point-only feature repeated per case.
                * 2-D ``(n_points, n_cases)``
                * 3-D ``(n_points, n_cases, n_aux)``
            sol : 'all', int or list[int]
                Which output channel(s) to keep after stacking. 'all' keeps
                every channel; an int selects a single channel; a list selects
                multiple channels.
            idx_flcc : 'all' or list[int]
                Subset of case indices to include.  Applied before sol
                selection.
            ref : dict or None
                Reference normalisation dict with keys 'mins' and 'maxs'
                (torch.Tensor).  If None, min/max are computed from the data.
            verbose : bool
                Print intermediate tensor shapes.

            Returns
            -------
            dict with keys:
                * ``'tensor'``  – raw joint tensor, shape (n_pts×n_cases, n_cols)
                * ``'scaled'``  – min-max normalised tensor, same shape
                * ``'mins'``    – per-column minimum values (1-D tensor)
                * ``'maxs'``    – per-column maximum values (1-D tensor)
                * ``'info'``    – dict with ``'ninputs'`` and ``'noutputs'``

            Examples
            --------
            ::

                result = SAM.Gardener.create_final_tensor(
                    tensor_ptos = coords,          # (500, 2)
                    tensor_flcc = flight_conds,    # (100, 2)
                    tensors_out = [cp_array],      # (500, 100)
                    tensors_aux = [],
                    sol='all',
                )
                # result['tensor'].shape → (50000, 5)
            """
            if tensors_aux is None:
                tensors_aux = []

            def _to_tensor(x):
                if isinstance(x, torch.Tensor):
                    return x.clone()
                elif isinstance(x, np.ndarray):
                    return torch.from_numpy(x).clone()
                raise TypeError(
                    "All inputs must be torch.Tensor or np.ndarray."
                )

            tensor_ptos = _to_tensor(tensor_ptos)
            tensor_flcc = _to_tensor(tensor_flcc)
            tensors_out = [_to_tensor(t) for t in tensors_out]
            tensors_aux = [_to_tensor(t) for t in tensors_aux]

            nptos  = tensor_ptos.shape[0]
            ncases = tensor_flcc.shape[0]

            if tensor_ptos.dim() == 1:
                tensor_ptos = tensor_ptos.unsqueeze(1)
            if tensor_flcc.dim() == 1:
                tensor_flcc = tensor_flcc.unsqueeze(1)

            # Normalise outputs to 3-D (n_points, n_cases, n_out)
            for i, out in enumerate(tensors_out):
                if out.dim() == 1:
                    raise ValueError(
                        f"tensors_out[{i}] must be at least 2-D (found 1-D)."
                    )
                if out.dim() == 2:
                    tensors_out[i] = out.unsqueeze(2)
                elif out.dim() > 3:
                    raise ValueError(
                        f"tensors_out[{i}] has {out.dim()} dims; expected 2 or 3."
                    )

            # ── Case selection ───────────────────────────────────────────────
            if idx_flcc == 'all':
                idx_selected = torch.arange(ncases)
            else:
                if not isinstance(idx_flcc, (list, tuple)):
                    raise TypeError("idx_flcc must be list, tuple or 'all'.")
                idx_selected = torch.tensor(idx_flcc, dtype=torch.long)
                if (idx_selected >= ncases).any() or (idx_selected < 0).any():
                    raise IndexError("idx_flcc contains out-of-range indices.")

            tensor_flcc = tensor_flcc[idx_selected, :]
            ncases = tensor_flcc.shape[0]
            # All outputs are 3-D here (1-D/4-D+ rejected above).
            tensors_out = [out[:, idx_selected, :] for out in tensors_out]
            new_aux = []
            for aux in tensors_aux:
                if aux.dim() == 1:
                    new_aux.append(aux)
                elif aux.dim() == 2:
                    new_aux.append(aux[:, idx_selected])
                elif aux.dim() == 3:
                    new_aux.append(aux[:, idx_selected, :])
            tensors_aux = new_aux

            # ── Channel selection ────────────────────────────────────────────
            if sol == 'all':
                pass
            elif isinstance(sol, int):
                tensors_out = [
                    out[:, :, sol:sol + 1] if out.shape[2] > 1 else out
                    for out in tensors_out
                ]
                tensors_aux = [
                    aux[:, :, sol:sol + 1]
                    if (aux.dim() == 3 and aux.shape[2] > 1) else aux
                    for aux in tensors_aux
                ]
            elif isinstance(sol, (list, tuple)):
                tensors_out = [
                    out[:, :, sol] if out.shape[2] > 1 else out
                    for out in tensors_out
                ]
                tensors_aux = [
                    aux[:, :, sol]
                    if (aux.dim() == 3 and aux.shape[2] > 1) else aux
                    for aux in tensors_aux
                ]
            else:
                raise TypeError("sol must be int, list of ints, or 'all'.")

            # ── Expand to row-wise (n_points × n_cases) ──────────────────────
            points_rep  = tensor_ptos.repeat(ncases, 1)
            flcc_exp    = tensor_flcc.repeat_interleave(nptos, dim=0)

            if verbose:
                print(f'points_repeated : {points_rep.shape}')
                print(f'flcc_expanded   : {flcc_exp.shape}')

            def _flatten_aux(aux):
                if aux.dim() == 1:
                    return aux.repeat(ncases).unsqueeze(1)
                elif aux.dim() == 2:
                    return aux.permute(1, 0).reshape(-1, 1)
                elif aux.dim() == 3:
                    return aux.permute(1, 0, 2).reshape(-1, aux.shape[2])
                raise RuntimeError(f"Unexpected aux dim {aux.dim()}.")

            def _flatten_out(out):
                return out.permute(1, 0, 2).reshape(-1, out.shape[2])

            aux_flat = []
            for aux in tensors_aux:
                flat = _flatten_aux(aux)
                if verbose:
                    print(f'aux dim {aux.dim()} → {flat.shape}')
                aux_flat.append(flat)

            out_flat = []
            for out in tensors_out:
                flat = _flatten_out(out)
                if verbose:
                    print(f'out {out.shape} → {flat.shape}')
                out_flat.append(flat)

            final_tensor = torch.cat(
                [points_rep, flcc_exp] + aux_flat + out_flat, dim=1
            )
            if verbose:
                print(f'Final tensor shape: {final_tensor.shape}')

            # ── Min-max normalisation ────────────────────────────────────────
            if ref is None:
                min_vals = final_tensor.min(dim=0, keepdim=True)[0]
                max_vals = final_tensor.max(dim=0, keepdim=True)[0]
            else:
                min_vals = ref['mins']
                max_vals = ref['maxs']

            denom = max_vals - min_vals
            denom[denom == 0] = 1e-8
            final_tensor_scaled = (final_tensor - min_vals) / denom

            aux_cols = sum(
                1 if a.dim() == 1 else 1 if a.dim() == 2 else a.shape[2]
                for a in tensors_aux
            )
            noutputs = sum(o.shape[2] for o in tensors_out)

            return {
                'tensor': final_tensor,
                'scaled': final_tensor_scaled,
                'mins':   min_vals.squeeze(),
                'maxs':   max_vals.squeeze(),
                'info': {
                    'ninputs':  tensor_ptos.shape[1] + tensor_flcc.shape[1] + aux_cols,
                    'noutputs': noutputs,
                },
            }

        @staticmethod
        def create_final_tensor_scored(
            tensor_ptos: torch.Tensor,
            tensor_flcc: torch.Tensor,
            tensor_out: torch.Tensor,
            score_law: str,
            sol='all',
            score_csv_path=None,
            n=None,
            ref=None,
            verbose: bool = False,
        ) -> dict:
            """
            Assemble a joint tensor and attach an importance score to each
            row based on the output value distribution.

            The score rewards under-represented value ranges so that training
            samplers can up-weight rare regions of the output space.

            Parameters
            ----------
            tensor_ptos : torch.Tensor or np.ndarray, shape (n_points, n_coord)
            tensor_flcc : torch.Tensor or np.ndarray, shape (n_cases, n_dvars)
            tensor_out  : torch.Tensor or np.ndarray, shape (n_points, n_cases, n_outputs)
                Must be 3-D; 2-D arrays are automatically unsqueezed.
            score_law : str
                Formula used to derive the per-bin importance weight from
                frequency.  Options:

                * ``'log10'``    – ``1 / log10(freq)``
                * ``'inv'``      – ``1 / freq``
                * ``'sqrt_inv'`` – ``1 / sqrt(freq)``
                * ``'exp_inv'``  – ``exp(-freq / max_freq)``
                * ``'linear'``   – ``1 - freq / max_freq``

            sol : int, list[int] or 'all'
                Output channel(s) to keep. The channel axis is kept either
                way, so the scores always have one column per channel.
            score_csv_path : str or None
                If provided, saves one CSV of scores per output variable to
                this directory.
            n : int or None
                Limit to the first *n* cases.
            ref : dict or None
                Reference normalisation dict (keys 'mins', 'maxs').
            verbose : bool
                Print progress information.

            Returns
            -------
            dict with keys: 'tensor', 'scaled', 'mins', 'maxs', 'score',
            'score_array', 'n_vec', 'bin_vec', 'score_per_bin', 'info'.

            Examples
            --------
            ::

                result = SAM.Gardener.create_final_tensor_scored(
                    tensor_ptos, tensor_flcc, tensor_out,
                    score_law='inv',
                )
                weights = result['score']   # shape (n_pts × n_cases, n_out)
            """
            # numpy or torch in, like create_final_tensor.
            def _to_tensor(x):
                if isinstance(x, torch.Tensor):
                    return x.clone()
                if isinstance(x, np.ndarray):
                    return torch.from_numpy(x).clone()
                raise TypeError("Inputs must be torch.Tensor or np.ndarray.")

            tensor_ptos = _to_tensor(tensor_ptos)
            tensor_flcc = _to_tensor(tensor_flcc)
            tensor_out  = _to_tensor(tensor_out)

            if len(tensor_out.shape) == 2:
                print('WARNING: tensor_out is 2-D; adding a third dimension.')
                tensor_out = tensor_out.unsqueeze(2)
            elif len(tensor_out.shape) == 1:
                raise ValueError(
                    "tensor_out must be 3-D but received a 1-D tensor."
                )

            if n is not None:
                tensor_flcc = tensor_flcc[:n, :]
                tensor_out  = tensor_out[:, :n, :]

            # Keep the channel axis: an int picks one channel, a list several.
            if sol != 'all':
                idx = [sol] if isinstance(sol, (int, np.integer)) else list(sol)
                tensor_out = tensor_out[:, :, idx]

            if verbose:
                print('BUILDING SCORED DATASET\n')
                print(f'  Ptos : {tensor_ptos.shape}')
                print(f'  FLCC : {tensor_flcc.shape}')
                print(f'  out  : {tensor_out.shape}')

            P, F, C = tensor_out.shape

            points_rep  = tensor_ptos.repeat(tensor_flcc.size(0), 1)
            flcc_exp    = tensor_flcc.repeat_interleave(tensor_ptos.size(0), dim=0)
            out_flat    = tensor_out.permute(1, 0, 2).reshape(-1, C)

            tensor_score   = torch.zeros_like(out_flat)
            n_vec, bin_vec, score_per_bin_vec = [], [], []

            for c in range(out_flat.shape[1]):
                freq, bins = np.histogram(out_flat[:, c].numpy(), bins=100)

                if score_law == 'log10':
                    inv_freq = np.where(freq > 0, 1 / np.log10(freq + 1), 0)
                elif score_law == 'inv':
                    inv_freq = np.where(freq > 1, 1 / freq, 1)
                elif score_law == 'sqrt_inv':
                    inv_freq = np.where(freq > 0, 1 / np.sqrt(freq), 0)
                elif score_law == 'exp_inv':
                    max_n = max(freq.max(), 1)
                    inv_freq = np.exp(-freq / max_n)
                elif score_law == 'linear':
                    max_n = max(freq.max(), 1)
                    inv_freq = 1 - freq / max_n
                else:
                    raise ValueError(
                        f"score_law '{score_law}' not recognised. "
                        "Options: 'log10', 'inv', 'sqrt_inv', 'exp_inv', 'linear'."
                    )

                spb = inv_freq * np.ones(len(inv_freq))
                spb = np.nan_to_num(spb, nan=0.0)
                rng = spb.max() - spb.min()
                if rng > 0:
                    spb = (spb - spb.min()) / rng

                bin_idx = np.clip(
                    np.digitize(out_flat[:, c].numpy(), bins, right=True) - 1,
                    0, len(freq) - 1,
                )
                n_vec.append(freq)
                bin_vec.append(bin_idx)
                score_per_bin_vec.append(spb)
                tensor_score[:, c] = torch.from_numpy(spb[bin_idx])

            final_tensor = torch.cat((points_rep, flcc_exp, out_flat), dim=1)

            if ref is None:
                min_vals = final_tensor.min(dim=0, keepdim=True)[0]
                max_vals = final_tensor.max(dim=0, keepdim=True)[0]
            else:
                min_vals = ref['mins']
                max_vals = ref['maxs']

            denom = max_vals - min_vals
            denom[denom == 0] = 1e-8
            final_tensor_scaled = (final_tensor - min_vals) / denom

            tensor_score_ = tensor_score.reshape(P, F, C)
            if verbose:
                print(f'  tensor_score : {tensor_score_.shape}')
                print(f'  tensor       : {final_tensor.shape}')

            if score_csv_path is not None:
                for var in range(tensor_out.shape[2]):
                    header = ['x', 'y', 'z'] + [
                        f'case_{c}' for c in range(tensor_flcc.shape[0])
                    ]
                    df = pd.DataFrame(
                        torch.cat(
                            (tensor_ptos, tensor_score_[:, :, var]), dim=1
                        )
                    )
                    df.to_csv(
                        f'{score_csv_path}/tensor_score_var_{var}.csv',
                        header=header, index=False,
                    )
                print(f'Exported tensor_score CSVs to {score_csv_path}/')

            return {
                'tensor':        final_tensor,
                'scaled':        final_tensor_scaled,
                'mins':          min_vals.squeeze(),
                'maxs':          max_vals.squeeze(),
                'score':         torch.from_numpy(tensor_score.numpy().copy()),
                'score_array':   tensor_score_,
                'n_vec':         torch.tensor(np.array(n_vec, dtype=np.float32)),
                'bin_vec':       torch.tensor(np.array(bin_vec, dtype=np.int64)),
                'score_per_bin': torch.tensor(
                    np.array(score_per_bin_vec, dtype=np.float32)
                ),
                'info': {
                    'ninputs':  tensor_ptos.shape[1] + tensor_flcc.shape[1],
                    'noutputs': tensor_out.shape[2],
                },
            }

        @staticmethod
        def concatenate_sets(sets: tuple, ref: int = 0, score: bool = False):
            """
            Concatenate multiple joint-tensor result dicts along the row axis.

            Parameters
            ----------
            sets : tuple of dict
                Result dicts produced by ``create_final_tensor`` or
                ``create_final_tensor_scored``.
            ref : int
                Index of the dict whose 'mins', 'maxs' and 'info' are used
                in the output.
            score : bool
                Not yet implemented for scored datasets.

            Returns
            -------
            dict: Merged result dict.

            Examples
            --------
            ::

                merged = SAM.Gardener.concatenate_sets((result_a, result_b))
            """
            if score:
                raise NotImplementedError(
                    "concatenate_sets is not yet implemented for scored datasets."
                )

            if ref >= len(sets):
                raise ValueError(
                    f"ref ({ref}) must be a valid index in sets "
                    f"(0 to {len(sets) - 1})."
                )

            new_set = dict(sets[0])
            for one_set in sets[1:]:
                for key in ('tensor', 'scaled'):
                    new_set[key] = torch.cat(
                        (new_set[key], one_set[key]), dim=0
                    )
            for key in ('mins', 'maxs', 'info'):
                new_set[key] = sets[ref][key]

            return new_set

        @staticmethod
        def reduce_dataset_per_frequency(
            dataset: dict,
            lim: int,
            reduce_factor: float = 0.8,
            ref=None,
            plot_path=None,
        ) -> dict:
            """
            Remove a fraction of rows that fall into over-represented value
            bins of the output distribution.

            Parameters
            ----------
            dataset : dict
                Result from ``create_final_tensor_scored``.
            lim : int
                Frequency threshold above which a bin is considered
                over-represented.
            reduce_factor : float
                Fraction of over-represented rows to remove. Default 0.8.
            ref : dict or None
                Reference normalisation dict. If None, recomputed from data.
            plot_path : str or None
                If provided, saves ``hist_dataset_reduced.png`` there:
                histograms of the first output and its score, before and
                after filtering. The figure is closed, not shown.

            Returns
            -------
            dict: Filtered result dict with updated 'score', 'n_vec',
            'bin_vec' and normalisation. Scores are recomputed on each
            output column (``info['ninputs'] + c``).
            """
            n_vec = dataset['n_vec'][0]
            bins_to_check = torch.where(n_vec > lim)[0]
            ind_bin = torch.nonzero(
                torch.isin(dataset['bin_vec'][0], bins_to_check), as_tuple=True
            )[0]

            ind_perm = ind_bin[torch.randperm(ind_bin.shape[0])]
            to_remove = ind_perm[:int(ind_bin.shape[0] * reduce_factor)]

            final_mask = torch.ones_like(dataset['bin_vec'][0], dtype=torch.bool)
            final_mask[to_remove] = False

            final_tensor = dataset['tensor'][final_mask, :]

            if ref is None:
                min_vals = final_tensor.min(dim=0, keepdim=True)[0]
                max_vals = final_tensor.max(dim=0, keepdim=True)[0]
            else:
                min_vals = ref['mins']
                max_vals = ref['maxs']

            denom = max_vals - min_vals
            denom[denom == 0] = 1e-8
            final_tensor_scaled = (final_tensor - min_vals) / denom

            print(f'Filtered dataset shape: {final_tensor.shape}')
            n_outputs = dataset['score'].shape[1]

            n_vec_new, bin_vec_new = [], []
            tensor_score = torch.zeros((final_tensor.shape[0], n_outputs))

            # Output channel c is column ninputs + c of the joint tensor
            # (``-c`` picked column 0, the x coordinate, for c = 0).
            n_in = int(dataset['info']['ninputs'])
            for c in range(n_outputs):
                col = final_tensor[:, n_in + c].numpy()
                n, bins = np.histogram(col, bins=100)
                inv_freq = 1 / np.maximum(n, 1)
                scale_v = np.linspace(0, 1, len(inv_freq))
                spb = inv_freq * scale_v
                rng = spb.max() - spb.min()
                if rng > 0:
                    spb = (spb - spb.min()) / rng
                bin_idx = np.clip(
                    np.digitize(col, bins, right=True) - 1,
                    0, len(n) - 1,
                )
                n_vec_new.append(n)
                bin_vec_new.append(bin_idx)
                tensor_score[:, c] = torch.from_numpy(spb[bin_idx].T)

            if plot_path is not None:
                fig, ax = plt.subplots(2, 2, figsize=(10, 8))
                ax = ax.flatten()
                for i, (data_hist, title) in enumerate([
                    (final_tensor[:, n_in],       'Output 0 (filtered)'),
                    (dataset['tensor'][:, n_in],  'Output 0 (original)'),
                    (tensor_score[:, 0],          'Score 0 (filtered)'),
                    (dataset['score'][:, 0],      'Score 0 (original)'),
                ]):
                    ax[i].hist(data_hist, bins=100, color='steelblue',
                               alpha=0.7, edgecolor='black')
                    ax[i].set(title=title, xlabel='Value', ylabel='Frequency')
                    ax[i].set_yscale('log')
                    ax[i].grid(True, linestyle='--', alpha=0.5)
                fig.tight_layout()
                fig.savefig(os.path.join(plot_path, "hist_dataset_reduced.png"),
                            dpi=100)
                plt.close(fig)

            return {
                'tensor': final_tensor,
                'scaled': final_tensor_scaled,
                'mins':   min_vals.squeeze(),
                'maxs':   max_vals.squeeze(),
                'score':  tensor_score,
                'n_vec':  torch.from_numpy(np.array(n_vec_new)),
                'bin_vec': torch.from_numpy(np.array(bin_vec_new)),
                'info':   dataset['info'],
            }

    # =========================================================================
    # HDF5READER
    # =========================================================================
    class HDF5reader:
        """
        Thin wrapper around h5py for reading datasets as numpy arrays or
        torch tensors.

        Parameters
        ----------
        file_path : str
            Path to the .h5 file.
        verbose : bool
            If True, prints all dataset paths found in the file.

        Examples
        --------
        ::

            reader = SAM.HDF5reader('results.h5')
            arr = reader.load_to_numpy('group/dataset')
            t   = reader.load_to_tensor('group/dataset')
        """

        def __init__(self, file_path: str, verbose: bool = False):
            """Open an HDF5 file and index the datasets it contains.

            Parameters
            ----------
            file_path : str
                Path to the ``.h5`` file.
            verbose : bool, optional
                Print every dataset path and attribute while exploring.
                Default ``False``.

            Raises
            ------
            FileNotFoundError
                If *file_path* does not exist.

            Notes
            -----
            ``self.labels`` holds the path of every dataset in the file,
            top-level ones included (groups are not listed).
            """
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"File not found: {file_path}")
            self.file_path = file_path
            self.labels = []
            self._explore(verbose)

        def _explore(self, verbose: bool):
            """Walk the file and collect every dataset path into ``labels``.

            Parameters
            ----------
            verbose : bool
                Print each path and its attributes as they are visited.
            """
            with h5py.File(self.file_path, 'r') as f:
                def collect(name, obj):
                    if isinstance(obj, h5py.Dataset):
                        self.labels.append(name)
                    if verbose:
                        print(name)
                    for k, v in obj.attrs.items():
                        if verbose:
                            print(f"    {k}: {v}")
                f.visititems(collect)

        def print_keys(self):
            """Print all dataset paths in the file."""
            with h5py.File(self.file_path, 'r') as f:
                def printname(name, obj):
                    if isinstance(obj, h5py.Dataset):
                        print(name)
                f.visititems(printname)

        def load_to_numpy(
            self, key: str, show_data: bool = False, dtype=np.float32,
        ) -> np.ndarray:
            """
            Load a dataset as a numpy array.

            Parameters
            ----------
            key : str
                HDF5 dataset path (e.g. 'group/subgroup/dataset').
            show_data : bool
                If True, prints the array shape.
            dtype : numpy dtype or None
                Type numeric datasets are cast to. Default ``float32``;
                ``None`` keeps the file's type. Text datasets (e.g. the
                ``BCNames`` of a mesh) are returned as ``str`` arrays,
                whatever ``dtype`` says.
            """
            with h5py.File(self.file_path, 'r') as f:
                raw = f[key][()]
            raw = np.asarray(raw)
            if raw.dtype.kind in ('S', 'O', 'U'):
                arr = np.vectorize(
                    lambda v: v.decode() if isinstance(v, bytes) else str(v),
                    otypes=[str],
                )(raw) if raw.size else raw.astype(str)
                arr = np.char.strip(arr)
            else:
                arr = raw if dtype is None else raw.astype(dtype)
            if show_data:
                print(f"Dataset '{key}': shape={arr.shape}")
            return arr

        def load_to_tensor(self, key: str, show_data: bool = False) -> torch.Tensor:
            """
            Load a dataset as a float32 torch tensor.

            Parameters
            ----------
            key : str
                HDF5 dataset path.
            show_data : bool
                If True, prints the tensor shape.
            """
            with h5py.File(self.file_path, 'r') as f:
                raw = np.asarray(f[key][()])
            if raw.dtype.kind not in 'biuf':
                raise TypeError(
                    f"Dataset '{key}' is not numeric ({raw.dtype}); use "
                    "load_to_numpy for text datasets."
                )
            t = torch.tensor(raw, dtype=torch.float32)
            if show_data:
                print(f"Dataset '{key}': shape={t.shape}")
            return t

    # =========================================================================
    # BACKPACK
    # =========================================================================
    class Backpack:
        """
        Everything needed to get data off disk and into arrays.

        Backpack is the area the rest of the package leans on hardest:
        readers call it to locate case files, parse CODA monitor logs and
        build mesh connectivity. It groups four kinds of helper.

        Filename patterns
            :class:`pattern_pocket` infers the common pattern behind a
            set of filenames or folder names, matches against it, and
            rebuilds concrete names from values. This is how readers turn
            a ``folder_fmt`` such as ``'aoa_{}_mach_{}'`` into the list of
            case directories.
        Solver log parsing
            :meth:`read_cfd_times` and :meth:`get_df_from_csv` read CODA
            ``-out.txt`` wall times and monitor CSVs.
        Mesh helpers
            :meth:`get_unified_connectivity`,
            :meth:`cell_connectivity_in_order` and
            :meth:`ensure_cell_data` work on PyVista grids;
            :meth:`read_horses_mesh_h5`, :meth:`read_horses_hsol_header`
            and :meth:`horses_expected_vars` cover the HORSES3D
            high-order formats, with :class:`HorsesLazyField` standing in
            for a field that has not been read yet.
        Miscellaneous
            :meth:`eval_formula` evaluates an arithmetic expression
            through an AST parser instead of ``eval``;
            :meth:`same_columns` and :meth:`create_tensors_from_h5` are
            small array utilities.

        Notes
        -----
        Two pattern implementations live side by side:
        :class:`pattern_pocket` is the current one, and
        :class:`pattern_pocket_ant` is its superseded predecessor, kept
        only for callers that have not migrated. New code should use
        :class:`pattern_pocket`.
        """

        class pattern_pocket:
            """
            Current filename/folder pattern engine.

            A pattern can be inferred from a list of existing names
            (:meth:`FilenamePattern.from_files`) or written out
            explicitly (:meth:`FilenamePattern.from_template`, e.g.
            ``'aoa_{}_mach_{}'``). Once built it can test names
            (``match``, ``search``), scan a directory (``findall``) and
            rebuild a concrete name from values (``format``).

            :meth:`find_files` is the general directory lister used
            throughout the readers; it combines a pattern with plain
            ``endswith`` / ``contains`` filters.

            See Also
            --------
            pattern_pocket_ant : the superseded implementation.
            """

            @dataclass(slots=True)
            class FilenamePattern:
                """
                Represents a filename/folder pattern: its human-readable template,
                the equivalent compiled regex, and (optionally) the variable values
                it was inferred from.
                """

                template: str
                regex: str
                variables: list[dict] = field(default_factory=list)

                # compiled regex, built lazily in __post_init__ and cached
                _compiled: re.Pattern = field(init=False, repr=False, compare=False)

                def __post_init__(self):
                    self._compiled = re.compile(self.regex)

                # -- construction ---------------------------------------------------

                @classmethod
                def from_files(cls, files: list[str]) -> "SAM.Backpack.pattern_pocket.FilenamePattern":
                    """
                    Infer a FilenamePattern from a collection of filenames/paths.

                    Examples
                    --------
                    >>> FilenamePattern.from_files([
                    ...     "cylinder_p1.control",
                    ...     "cylinder_p2.control",
                    ...     "cylinder_p3.control",
                    ... ])
                    FilenamePattern(template='cylinder_p<number>.control', ...)
                    """

                    if len(files) == 0:
                        raise ValueError("No files supplied.")

                    names = [os.path.basename(f) for f in files]

                    tokenized = [
                        SAM.Backpack.pattern_pocket._tokenize_filename(name) for name in names
                    ]

                    n_tokens = len(tokenized[0])

                    if any(len(t) != n_tokens for t in tokenized):
                        raise ValueError("Files do not share the same token structure.")

                    template = []
                    regex = []
                    variables = []

                    for i in range(n_tokens):

                        values = [tokens[i] for tokens in tokenized]

                        if len(set(values)) == 1:
                            token = values[0]
                            template.append(token)
                            regex.append(re.escape(token))
                            continue

                        if all(re.fullmatch(r"\d+(?:\.\d+)?", v) for v in values):
                            kind, pat = "number", r"\d+(?:\.\d+)?"
                        elif all(v.isalpha() for v in values):
                            kind, pat = "string", r"[A-Za-z]+"
                        elif all(re.fullmatch(r"\w+", v) for v in values):
                            kind, pat = "identifier", r"\w+"
                        else:
                            kind, pat = "variable", r".+"

                        template.append(f"<{kind}>")
                        regex.append(pat)
                        variables.append({
                            "index": len(variables),
                            "type": kind,
                            "values": values,
                        })

                    return cls(
                        template="".join(template),
                        regex="".join(regex),
                        variables=variables,
                    )

                @classmethod
                def from_template(
                    cls,
                    template: str,
                    *,
                    numeric: Optional[bool] = None,
                ) -> "SAM.Backpack.pattern_pocket.FilenamePattern":
                    """
                    Build a FilenamePattern directly from a template string.

                    Two template dialects are supported:

                    - ``<number>``, ``<string>``, ``<identifier>``, ``<variable>``
                    placeholders (same vocabulary produced by ``from_files``).
                    - ``{}`` placeholders (as used by the old ``folder_fmt_to_pattern``),
                    enabled with ``numeric=True``, meaning "signed decimal number".

                    Cuando ``numeric=True``, además de ``{}`` se admiten placeholders
                    con nombre y formato, p.ej. ``{AoA:.4f}``, que se usan para
                    reconstruir nombres con ``.format()`` respetando ese formato.

                    ``numeric=None`` (default) picks the ``{}`` dialect by itself
                    when the template has ``{...}`` fields, so
                    ``from_template('aoa_{}_mach_{}')`` has two numeric slots.

                    Examples
                    --------
                    >>> FilenamePattern.from_template(
                    ...     "aoa_{AoA:.4f}_mach_{Mach:.4f}", numeric=True
                    ... )
                    >>> FilenamePattern.from_template("cylinder_p<number>.control")
                    """

                    if numeric is None:
                        numeric = re.search(r"\{[^{}]*\}", template) is not None

                    placeholders = {
                        "<number>": r"\d+",
                        "<string>": r"[A-Za-z]+",
                        "<identifier>": r"\w+",
                        "<variable>": r".+",
                    }

                    if numeric:
                        field_re = re.compile(r"\{([^{}:]*)(:[^{}]*)?\}")

                        regex_parts = []
                        variables = []
                        pos = 0

                        for m in field_re.finditer(template):

                            regex_parts.append(re.escape(template[pos:m.start()]))

                            name = m.group(1) or None
                            spec = m.group(2)[1:] if m.group(2) else ""

                            regex_parts.append(r"[-\d\.]+")
                            variables.append({
                                "index": len(variables),
                                "type": "number",
                                "name": name,
                                "spec": spec,
                                "values": [],
                            })

                            pos = m.end()

                        regex_parts.append(re.escape(template[pos:]))

                        regex = "^" + "".join(regex_parts) + "$"

                        return cls(template=template, regex=regex, variables=variables)

                    token_re = re.compile(
                        r"<number>|<string>|<identifier>|<variable>|[^<]+"
                    )

                    regex_parts = []
                    variables = []

                    for tok in token_re.findall(template):
                        if tok in placeholders:
                            regex_parts.append(placeholders[tok])
                            variables.append({
                                "index": len(variables),
                                "type": tok.strip("<>"),
                                "values": [],
                            })
                        else:
                            regex_parts.append(re.escape(tok))

                    regex = "^" + "".join(regex_parts) + "$"

                    return cls(template=template, regex=regex, variables=variables)

                # -- usage ------------------------------------------------------------

                def match(self, name: str) -> bool:
                    """Return True if `name` fully matches this pattern."""
                    return self._compiled.fullmatch(os.path.basename(name)) is not None

                def search(self, name: str) -> re.Match | None:
                    """Return a Match if the pattern is found in the base name of
                    `name` (the folder part is dropped, as in :meth:`match`)."""
                    return self._compiled.search(os.path.basename(name))

                def findall(self, path: str, **kwargs) -> list[str]:
                    """
                    Find files in `path` whose names match this pattern.
                    Internally delegates to `find_files`.
                    """
                    return SAM.Backpack.pattern_pocket.find_files(
                        path,
                        pattern=self,
                        **kwargs,
                    )

                def format(self, *values, **named_values) -> str:
                    """
                    Reconstruct a concrete filename/foldername from this pattern's
                    template.

                    - Dialecto ``<number>``/``<string>``/... : usa `*values` en orden.
                    - Dialecto ``numeric=True`` (``{name:spec}``): usa `**named_values`,
                    respetando el `spec` de formato original de cada campo.

                    Examples
                    --------
                    >>> p = FilenamePattern.from_template(
                    ...     "aoa_{AoA:.4f}_mach_{Mach:.4f}", numeric=True
                    ... )
                    >>> p.format(AoA=-3.5, Mach=0.75)
                    'aoa_-3.5000_mach_0.7500'
                    """

                    # ``{}`` dialect (from_template numeric): its variables carry a
                    # format spec. Named fields take **named_values, the others
                    # take *values in order.
                    if any("spec" in v for v in self.variables):

                        field_re = re.compile(r"\{([^{}:]*)(:[^{}]*)?\}")
                        parts = []
                        pos = 0
                        positional = iter(values)

                        for m in field_re.finditer(self.template):
                            parts.append(self.template[pos:m.start()])
                            name = m.group(1)
                            spec = m.group(2)[1:] if m.group(2) else ""
                            if name and name in named_values:
                                value = named_values[name]
                            else:
                                try:
                                    value = next(positional)
                                except StopIteration:
                                    raise ValueError(
                                        f"No value for field {m.group(0)!r} of "
                                        f"template '{self.template}'."
                                    ) from None
                            parts.append(format(value, spec))
                            pos = m.end()

                        parts.append(self.template[pos:])

                        return "".join(parts)

                    # dialecto <number>/<string>/<identifier>/<variable>
                    n_placeholders = len(self.variables)

                    if n_placeholders != len(values):
                        raise ValueError(
                            f"Expected {n_placeholders} value(s) for template "
                            f"'{self.template}', got {len(values)}."
                        )

                    token_re = re.compile(
                        r"<number>|<string>|<identifier>|<variable>|[^<]+"
                    )

                    values_iter = iter(values)
                    parts = []

                    for tok in token_re.findall(self.template):
                        if tok in ("<number>", "<string>", "<identifier>", "<variable>"):
                            parts.append(str(next(values_iter)))
                        else:
                            parts.append(tok)

                    return "".join(parts)

                @property
                def compiled(self) -> re.Pattern:
                    """El re.Pattern compilado, equivalente al valor que devolvía
                    la antigua folder_fmt_to_pattern()."""
                    return self._compiled
                
            # -- shared tokenizer, used only by from_files ---------------------------

            @staticmethod
            def _tokenize_filename(filename: str) -> list[str]:
                """
                Split a filename into alternating alphabetic, numeric and separator
                tokens.

                Examples
                --------
                >>> _tokenize_filename("cylinder_p3.control")
                ['cylinder', '_', 'p', '3', '.control']
                """
                # A decimal number is one token ("0.75"), not "0", ".", "75".
                return re.findall(
                    r"[A-Za-z]+|\d+(?:\.\d+)?|[^A-Za-z\d]+", filename
                )

            # -- find_files, unchanged except for the new `pattern=` shortcut --------

            @staticmethod
            def find_files(
                path: str,
                *,
                pattern=None,
                endswith=None,
                contains=None,
                not_contains=None,
                literal: bool = True,
                ignore_case: bool = False,
                sort: bool = True,
                verbose: bool = True,
            ) -> list[str]:
                r"""
                Return files inside a directory whose filenames satisfy one or more
                filtering criteria.

                Every filter accepts either a single string or any iterable of strings.
                Filters are combined using logical **AND**, while multiple patterns inside
                the same filter are combined using logical **OR**.

                Patterns can be interpreted either as literal strings or as regular
                expressions.

                Parameters
                ----------
                path : str
                    Directory to search.

                endswith : str | Iterable[str] | None, optional
                    Filename suffix(es).

                    When ``literal=True`` this behaves similarly to ``str.endswith()``.
                    When ``literal=False`` each pattern is interpreted as a regular
                    expression that must finish at the end of the filename.

                contains : str | Iterable[str] | None, optional
                    Pattern(s) that must appear somewhere in the filename.

                not_contains : str | Iterable[str] | None, optional
                    Pattern(s) that must **not** appear in the filename.

                literal : bool, default=True
                    Whether the supplied patterns are literal strings.

                    * ``True`` → patterns are escaped with ``re.escape()``.
                    * ``False`` → patterns are interpreted as regular expressions.

                ignore_case : bool, default=False
                    Perform case-insensitive matching.

                sort : bool, default=True
                    Sort the returned list alphabetically.

                verbose : bool, default=True
                    Print a warning if no files are found.

                Returns
                -------
                list[str]
                    Absolute paths of all matching files.

                Examples
                --------
                Find every HDF5 file::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".h5"
                    )

                Find every VTU or HDF5 file::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=[".vtu", ".h5"]
                    )

                Find every file containing "surface"::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        contains="surface"
                    )

                Find every VTU file except backups::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".vtu",
                        not_contains="_backup"
                    )

                Find every file ending with "_p<number>.hsol"::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=r"_p\d+\.hsol",
                        literal=False
                    )

                Find files whose name contains either Mach 0.7 or Mach 0.8::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        contains=[
                            r"mach_0\.7",
                            r"mach_0\.8",
                        ],
                        literal=False
                    )

                Find every solution file regardless of case::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".H5",
                        ignore_case=True
                    )
                """

                if pattern is not None:
                    contains = pattern.regex
                    literal = False

                def _compile_patterns(
                    patterns,
                    *,
                    literal: bool = True,
                    ignore_case: bool = False,
                ):
                    """
                    Compile one or more search patterns into regular expressions.

                    Parameters
                    ----------
                    patterns : str | Iterable[str] | None
                        Pattern or collection of patterns. If *None*, *None* is returned.
                    literal : bool, default=True
                        If True, patterns are treated as literal strings and escaped with
                        ``re.escape()``. Otherwise, they are interpreted as regular
                        expressions.
                    ignore_case : bool, default=False
                        Compile expressions with ``re.IGNORECASE``.

                    Returns
                    -------
                    list[re.Pattern] | None
                        List of compiled regular expressions, or *None* if *patterns* is
                        *None*.
                    """

                    if patterns is None:
                        return None

                    if isinstance(patterns, str):
                        patterns = [patterns]
                    elif not isinstance(patterns, Iterable):
                        patterns = [patterns]

                    flags = re.IGNORECASE if ignore_case else 0

                    return [
                        re.compile(re.escape(p) if literal else p, flags)
                        for p in patterns
                    ]
                
                def _matches(
                    text: str,
                    patterns,
                    *,
                    mode: str = "search",
                ):
                    """
                    Check whether *text* matches at least one compiled regular expression.

                    Parameters
                    ----------
                    text : str
                        String to evaluate.
                    patterns : list[re.Pattern] | None
                        Compiled patterns.
                    mode : {'search', 'end'}
                        Matching mode.

                        * ``'search'`` : equivalent to ``re.search()``.
                        * ``'end'`` : pattern must end at the end of the string.

                    Returns
                    -------
                    bool
                    """

                    if patterns is None:
                        return True

                    if mode == "search":
                        return any(p.search(text) for p in patterns)

                    if mode == "end":
                        return any(
                            p.search(text) and p.search(text).end() == len(text)
                            for p in patterns
                        )

                    raise ValueError(f"Unknown mode '{mode}'.")

                if not os.path.isdir(path):
                    raise NotADirectoryError(path)

                endswith = _compile_patterns(
                    endswith,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                contains = _compile_patterns(
                    contains,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                not_contains = _compile_patterns(
                    not_contains,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                files = []

                for entry in os.scandir(path):

                    if not entry.is_file():
                        continue

                    name = entry.name

                    if not _matches(
                        name,
                        endswith,
                        mode="end",
                    ):
                        continue

                    if not _matches(
                        name,
                        contains,
                        mode="search",
                    ):
                        continue

                    if (
                        not_contains is not None
                        and _matches(
                            name,
                            not_contains,
                            mode="search",
                        )
                    ):
                        continue

                    files.append(entry.path)

                if sort:
                    files.sort()

                if verbose and not files:
                    print(f"WARNING: No files found in '{path}'.")

                return files
        
        class pattern_pocket_ant:
            """
            Superseded filename pattern engine. Do not use in new code.

            This is the earlier implementation of what
            :class:`pattern_pocket` now does, kept in place only so that
            existing callers keep working. Its ``FilenamePattern`` is a
            plain dataclass holding the regex as a string (the current one
            compiles and caches it), and its ``find_files`` has a
            different filtering contract.

            .. deprecated::
                Use :class:`pattern_pocket` instead. Nothing new should
                reference this class; it is a candidate for removal once
                the remaining callers are migrated.
            """

            @dataclass(slots=True)
            class FilenamePattern:
                """
                Information describing a filename pattern.
                """

                template: str
                regex: str
                variables: list[dict]
            
            @staticmethod
            def infer_filename_pattern(files: list[str]) -> FilenamePattern:
                """
                Infer the common filename pattern from a collection of files.

                Parameters
                ----------
                files : list[str]
                    File names or file paths.

                Returns
                -------
                FilenamePattern

                Examples
                --------
                >>> infer_filename_pattern([
                ...     "cylinder_p1.control",
                ...     "cylinder_p2.control",
                ...     "cylinder_p3.control"
                ... ])

                template:
                    cylinder_p<number>.control

                regex:
                    cylinder_p\\d+\\.control
                """

                if len(files) == 0:
                    raise ValueError("No files supplied.")

                names = [os.path.basename(f) for f in files]

                tokenized = [
                    SAM.Backpack.pattern_pocket._tokenize_filename(name)
                    for name in names
                ]

                n_tokens = len(tokenized[0])

                if any(len(t) != n_tokens for t in tokenized):
                    raise ValueError(
                        "Files do not share the same token structure."
                    )

                template = []
                regex = []
                variables = []

                for i in range(n_tokens):

                    values = [tokens[i] for tokens in tokenized]

                    if len(set(values)) == 1:

                        token = values[0]

                        template.append(token)
                        regex.append(re.escape(token))
                        continue

                    if all(v.isdigit() for v in values):

                        template.append("<number>")
                        regex.append(r"\d+")

                        variables.append({
                            "index": len(variables),
                            "type": "number",
                            "values": values,
                        })

                    elif all(v.isalpha() for v in values):

                        template.append("<string>")
                        regex.append(r"[A-Za-z]+")

                        variables.append({
                            "index": len(variables),
                            "type": "string",
                            "values": values,
                        })

                    elif all(re.fullmatch(r"\w+", v) for v in values):

                        template.append("<identifier>")
                        regex.append(r"\w+")

                        variables.append({
                            "index": len(variables),
                            "type": "identifier",
                            "values": values,
                        })

                    else:

                        template.append("<variable>")
                        regex.append(r".+")

                        variables.append({
                            "index": len(variables),
                            "type": "variable",
                            "values": values,
                        })

                return SAM.Backpack.pattern_pocket.FilenamePattern(
                    template="".join(template),
                    regex="".join(regex),
                    variables=variables,
                )
            
            @staticmethod
            def _tokenize_filename(filename: str) -> list[str]:
                """
                Split a filename into alternating alphabetic, numeric and separator
                tokens.

                Examples
                --------
                >>> _tokenize_filename("cylinder_p3.control")
                ['cylinder', '_', 'p', '3', '.control']

                >>> _tokenize_filename("AoA10_M07.h5")
                ['AoA', '10', '_M', '07', '.h5']
                """

                return re.findall(r"[A-Za-z]+|\d+|[^A-Za-z\d]+", filename)
            
            @staticmethod
            def find_files(
                path: str,
                *,
                endswith=None,
                contains=None,
                not_contains=None,
                literal: bool = True,
                ignore_case: bool = False,
                sort: bool = True,
                verbose: bool = True,
            ) -> list[str]:
                r"""
                Return files inside a directory whose filenames satisfy one or more
                filtering criteria.

                Every filter accepts either a single string or any iterable of strings.
                Filters are combined using logical **AND**, while multiple patterns inside
                the same filter are combined using logical **OR**.

                Patterns can be interpreted either as literal strings or as regular
                expressions.

                Parameters
                ----------
                path : str
                    Directory to search.

                endswith : str | Iterable[str] | None, optional
                    Filename suffix(es).

                    When ``literal=True`` this behaves similarly to ``str.endswith()``.
                    When ``literal=False`` each pattern is interpreted as a regular
                    expression that must finish at the end of the filename.

                contains : str | Iterable[str] | None, optional
                    Pattern(s) that must appear somewhere in the filename.

                not_contains : str | Iterable[str] | None, optional
                    Pattern(s) that must **not** appear in the filename.

                literal : bool, default=True
                    Whether the supplied patterns are literal strings.

                    * ``True`` → patterns are escaped with ``re.escape()``.
                    * ``False`` → patterns are interpreted as regular expressions.

                ignore_case : bool, default=False
                    Perform case-insensitive matching.

                sort : bool, default=True
                    Sort the returned list alphabetically.

                verbose : bool, default=True
                    Print a warning if no files are found.

                Returns
                -------
                list[str]
                    Absolute paths of all matching files.

                Examples
                --------
                Find every HDF5 file::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".h5"
                    )

                Find every VTU or HDF5 file::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=[".vtu", ".h5"]
                    )

                Find every file containing "surface"::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        contains="surface"
                    )

                Find every VTU file except backups::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".vtu",
                        not_contains="_backup"
                    )

                Find every file ending with "_p<number>.hsol"::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=r"_p\d+\.hsol",
                        literal=False
                    )

                Find files whose name contains either Mach 0.7 or Mach 0.8::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        contains=[
                            r"mach_0\.7",
                            r"mach_0\.8",
                        ],
                        literal=False
                    )

                Find every solution file regardless of case::

                    files = SAM.Backpack.pattern_pocket.find_files(
                        "/data",
                        endswith=".H5",
                        ignore_case=True
                    )
                """
                
                def _compile_patterns(
                    patterns,
                    *,
                    literal: bool = True,
                    ignore_case: bool = False,
                ):
                    """
                    Compile one or more search patterns into regular expressions.

                    Parameters
                    ----------
                    patterns : str | Iterable[str] | None
                        Pattern or collection of patterns. If *None*, *None* is returned.
                    literal : bool, default=True
                        If True, patterns are treated as literal strings and escaped with
                        ``re.escape()``. Otherwise, they are interpreted as regular
                        expressions.
                    ignore_case : bool, default=False
                        Compile expressions with ``re.IGNORECASE``.

                    Returns
                    -------
                    list[re.Pattern] | None
                        List of compiled regular expressions, or *None* if *patterns* is
                        *None*.
                    """

                    if patterns is None:
                        return None

                    if isinstance(patterns, str):
                        patterns = [patterns]
                    elif not isinstance(patterns, Iterable):
                        patterns = [patterns]

                    flags = re.IGNORECASE if ignore_case else 0

                    return [
                        re.compile(re.escape(p) if literal else p, flags)
                        for p in patterns
                    ]
                
                def _matches(
                    text: str,
                    patterns,
                    *,
                    mode: str = "search",
                ):
                    """
                    Check whether *text* matches at least one compiled regular expression.

                    Parameters
                    ----------
                    text : str
                        String to evaluate.
                    patterns : list[re.Pattern] | None
                        Compiled patterns.
                    mode : {'search', 'end'}
                        Matching mode.

                        * ``'search'`` : equivalent to ``re.search()``.
                        * ``'end'`` : pattern must end at the end of the string.

                    Returns
                    -------
                    bool
                    """

                    if patterns is None:
                        return True

                    if mode == "search":
                        return any(p.search(text) for p in patterns)

                    if mode == "end":
                        return any(
                            p.search(text) and p.search(text).end() == len(text)
                            for p in patterns
                        )

                    raise ValueError(f"Unknown mode '{mode}'.")

                if not os.path.isdir(path):
                    raise NotADirectoryError(path)

                endswith = _compile_patterns(
                    endswith,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                contains = _compile_patterns(
                    contains,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                not_contains = _compile_patterns(
                    not_contains,
                    literal=literal,
                    ignore_case=ignore_case,
                )

                files = []

                for entry in os.scandir(path):

                    if not entry.is_file():
                        continue

                    name = entry.name

                    if not _matches(
                        name,
                        endswith,
                        mode="end",
                    ):
                        continue

                    if not _matches(
                        name,
                        contains,
                        mode="search",
                    ):
                        continue

                    if (
                        not_contains is not None
                        and _matches(
                            name,
                            not_contains,
                            mode="search",
                        )
                    ):
                        continue

                    files.append(entry.path)

                if sort:
                    files.sort()

                if verbose and not files:
                    print(f"WARNING: No files found in '{path}'.")

                return files

            @staticmethod
            def folder_fmt_to_pattern(folder_fmt: str) -> re.Pattern:
                """
                Convert a folder format string such as ``'aoa_{}_mach_{}'`` into
                a compiled regex that matches corresponding folder names.

                ``{}`` placeholders are replaced with ``[-\\d\\.]+`` to capture
                any signed decimal number.

                Parameters
                ----------
                folder_fmt : str
                    Format string where ``{}`` denotes a numeric placeholder.

                Returns
                -------
                re.Pattern

                Examples
                --------
                ::

                    pat = SAM.Backpack.pattern_pocket.folder_fmt_to_pattern('aoa_{}_mach_{}')
                    assert pat.match('aoa_-3.50_mach_0.750')
                """
                parts = folder_fmt.split("_")
                regex_parts = [
                    r"[-\d\.]+" if "{" in p and "}" in p else re.escape(p)
                    for p in parts
                ]
                return re.compile(f"^{'_'.join(regex_parts)}$")
        
        @staticmethod
        def read_cfd_times(case_path: str, verbose: bool = True) -> Optional[dict]:
            """
            Extract wall-clock timing information from a CODA ``-out.txt``
            file.

            Parameters
            ----------
            case_path : str
                Simulation folder path.
            verbose : bool
                Warn if the file is missing or ambiguous.

            Returns
            -------
            dict with keys:
                'start_time', 'end_time', 'total_duration',
                'stage_times_hours', 'stage_total_hours'.
            Returns None if no file is found or multiple files exist.
            Time stamps may carry any zone abbreviation; for UTC/GMT,
            WET/WEST, CET/CEST and EET/EEST the times are zone-aware, so
            ``total_duration`` is right across a daylight-saving change.

            Examples
            --------
            ::

                info = SAM.Backpack.read_cfd_times('/data/sim/aoa_3.0_mach_0.75')
                print(info['stage_total_hours'])
            """
            files = SAM.Backpack.pattern_pocket.find_files(
                case_path, endswith="-out.txt", verbose=False
            )
            if not files:
                if verbose:
                    print(f"WARNING: No -out.txt file in {case_path}.")
                return None
            if len(files) > 1:
                if verbose:
                    print(f"WARNING: Multiple -out.txt files in {case_path}.")
                return None

            with open(files[0], 'r') as fh:
                content = fh.read()

            # `date` stamps, any time-zone abbreviation (CEST in summer, CET
            # in winter…). Known zones get their UTC offset, so a run that
            # crosses a daylight-saving change still gives the right length.
            date_pat = (
                r'\w{3} +(\w{3} +\d{1,2} +\d{2}:\d{2}:\d{2}) +([A-Z]{2,5}) +(\d{4})'
            )
            matches = re.findall(date_pat, content)
            if len(matches) < 2:
                raise ValueError("Insufficient time stamps found.")

            from datetime import timedelta, timezone
            offsets = {'UTC': 0, 'GMT': 0, 'WET': 0, 'WEST': 1,
                       'CET': 1, 'CEST': 2, 'EET': 2, 'EEST': 3}

            def _stamp(m):
                t = datetime.strptime(f"{m[0]} {m[2]}", "%b %d %H:%M:%S %Y")
                if m[1] in offsets:
                    t = t.replace(tzinfo=timezone(timedelta(hours=offsets[m[1]])))
                return t

            start_time, end_time = _stamp(matches[0]), _stamp(matches[-1])
            if (start_time.tzinfo is None) != (end_time.tzinfo is None):
                start_time = start_time.replace(tzinfo=None)
                end_time = end_time.replace(tzinfo=None)

            stage_pat = (
                r'TimeIntegration::Iterate\(\)\s+([\d.]+)\s+\[(h|min|days)\] '
                r'\(wall clock time\)'
            )
            stage_hours = []
            for value, unit in re.findall(stage_pat, content):
                t = float(value)
                if unit == 'min':
                    t /= 60.0
                elif unit == 'days':
                    t *= 24.0
                stage_hours.append(t)

            return {
                'start_time':       start_time,
                'end_time':         end_time,
                'total_duration':   end_time - start_time,
                'stage_times_hours': stage_hours,
                'stage_total_hours': sum(stage_hours),
            }

        @staticmethod
        def eval_formula(formula: str, env: dict, allowed_funcs: dict):
            """Evaluate an arithmetic expression without ``eval``.

            Allowed: names from ``env`` plus ``pi`` (columns, externals…),
            numeric constants, ``np.pi``/``np.e``, ``+ - * / ** %``, unary
            ``-``, and calls to ``allowed_funcs`` or whitelisted
            ``np.<func>``. Anything else raises ``ValueError``.

            Examples
            --------
            ::

                SAM.Backpack.eval_formula('aoa * pi / 180', {'aoa': 4.0}, {})
                SAM.Backpack.eval_formula('np.sin(a)', {'a': 0.5}, {})
            """
            import ast

            allowed_binops = (
                ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.Mod,
            )
            _NP_WHITELIST = {
                "sin", "cos", "tan", "arcsin", "arccos", "arctan",
                "exp", "log", "log10", "sqrt", "power", "abs",
                "minimum", "maximum", "clip",
            }

            def _to_value(node):
                if isinstance(node, ast.Expression):
                    return _to_value(node.body)
                if isinstance(node, ast.Constant):
                    if isinstance(node.value, (int, float, np.number)):
                        return node.value
                    raise ValueError(f"Constants of type {type(node.value)} are not allowed.")
                if isinstance(node, ast.Name):
                    # full_env = env + pi/np (looked up at call time).
                    if node.id not in full_env:
                        raise ValueError(
                            f"Unknown name '{node.id}' in formula. "
                            f"Available: {sorted(full_env)}."
                        )
                    return full_env[node.id]
                if (isinstance(node, ast.Attribute)
                        and isinstance(node.value, ast.Name)
                        and node.value.id == "np" and node.attr in ("pi", "e")):
                    return getattr(np, node.attr)
                if isinstance(node, ast.BinOp):
                    if not isinstance(node.op, allowed_binops):
                        raise ValueError(
                            f"Operator {type(node.op).__name__} is not allowed."
                        )
                    return _binop(node.op, _to_value(node.left), _to_value(node.right))
                if isinstance(node, ast.UnaryOp):
                    if not isinstance(node.op, (ast.UAdd, ast.USub)):
                        raise ValueError(
                            f"Operator {type(node.op).__name__} is not allowed."
                        )
                    val = _to_value(node.operand)
                    return +val if isinstance(node.op, ast.UAdd) else -val
                if isinstance(node, ast.Call):
                    func = _resolve_callable(node.func)
                    args = [_to_value(a) for a in node.args]
                    if node.keywords:
                        raise ValueError("Keyword arguments are not allowed.")
                    return func(*args)
                raise ValueError(f"Expression '{ast.dump(node)}' is not allowed.")

            def _binop(op, left, right):
                if isinstance(op, ast.Add):
                    return left + right
                if isinstance(op, ast.Sub):
                    return left - right
                if isinstance(op, ast.Mult):
                    return left * right
                if isinstance(op, ast.Div):
                    return left / right
                if isinstance(op, ast.Pow):
                    return left ** right
                return left % right

            def _resolve_callable(func):
                if isinstance(func, ast.Name):
                    if func.id not in allowed_funcs:
                        raise ValueError(
                            f"Function '{func.id}' is not allowed. "
                            f"Available: {sorted(allowed_funcs)}."
                        )
                    return allowed_funcs[func.id]
                if isinstance(func, ast.Attribute):
                    if (
                        isinstance(func.value, ast.Name)
                        and func.value.id == "np"
                        and func.attr in _NP_WHITELIST
                    ):
                        return getattr(np, func.attr)
                    raise ValueError(
                        f"Function '{ast.dump(func)}' is not allowed."
                    )
                raise ValueError(f"Function '{ast.dump(func)}' is not allowed.")

            full_env = dict(env)
            full_env.setdefault("pi", np.pi)
            full_env.setdefault("np", np)
            try:
                tree = ast.parse(formula, mode="eval")
            except SyntaxError as e:
                raise ValueError(f"Invalid formula syntax: {e}") from e
            return _to_value(tree)

        @staticmethod
        def same_columns(
            array: np.ndarray,
            atol: float = 1e-6,
            rtol: float = 1e-5,
        ) -> bool:
            """
            Check whether all "slices" along the first axis of *array* are
            numerically identical.

            Parameters
            ----------
            array : np.ndarray, shape (n_cases, n_points, n_dim)
                Stack of arrays to compare.
            atol : float
                Absolute tolerance. Default 1e-6.
            rtol : float
                Relative tolerance. Default 1e-5.

            Returns
            -------
            bool: True if all slices agree within tolerance.

            Examples
            --------
            ::

                stack = np.stack([mesh_a, mesh_b], axis=0)
                assert SAM.Backpack.same_columns(stack)
            """
            base = array[0]
            equal = True
            for i in range(1, array.shape[0]):
                if not np.allclose(base, array[i], atol=atol, rtol=rtol):
                    equal = False
                    diff_abs = np.abs(base - array[i])
                    diff_rel = diff_abs / (np.abs(base) + rtol)
                    n_diff = np.count_nonzero(
                        np.any((diff_abs > atol) & (diff_rel > rtol), axis=1)
                    )
                    print(
                        f"\nSlice {i} differs from slice 0 in {n_diff} points."
                    )
            return equal

        @staticmethod
        def get_unified_connectivity(mesh: pv.UnstructuredGrid) -> np.ndarray:
            """
            Build a padded connectivity array from a PyVista mesh that may
            contain mixed element types.

            Cells with fewer nodes than the maximum are padded with ``-1``.

            Parameters
            ----------
            mesh : pv.UnstructuredGrid

            Returns
            -------
            np.ndarray, shape (n_cells, max_nodes_per_cell)

            Examples
            --------
            ::

                conec = SAM.Backpack.get_unified_connectivity(mesh)

            Warnings
            --------
            ``mesh.cells_dict`` **groups cells by element type**, so the
            rows of the returned array follow that grouping and *not* the
            mesh's original cell order.  Indexing the result with a mask
            built in original cell order (e.g. from ``cell_data``) selects
            the wrong rows on any mixed-type mesh.  Use
            :meth:`cell_connectivity_in_order` when row order must match
            the mesh's own cell order.
            """
            cell_dict = mesh.cells_dict
            max_nodes = max(arr.shape[1] for arr in cell_dict.values())
            total_cells = sum(arr.shape[0] for arr in cell_dict.values())
            connectivity = np.full((total_cells, max_nodes), -1, dtype=int)
            start = 0
            for _, cells in cell_dict.items():
                n = cells.shape[0]
                connectivity[start:start + n, :cells.shape[1]] = cells
                start += n
            return connectivity

        @staticmethod
        def cell_connectivity_in_order(mesh: pv.UnstructuredGrid) -> np.ndarray:
            """
            Padded connectivity of *mesh*, in the mesh's **own cell order**.

            Unlike :meth:`get_unified_connectivity` — which walks
            ``cells_dict`` and therefore groups cells by element type —
            this reads the raw VTK offset/connectivity arrays, so row ``i``
            of the result always describes cell ``i`` of *mesh*.  That is
            what makes it safe to combine with a boolean mask taken from
            ``mesh.cell_data`` (e.g. ``CADGroupID``).

            Node indices refer to ``mesh.points``.  When *mesh* is the
            result of ``extract_cells``, they therefore refer to the
            extracted subset, already renumbered by PyVista.

            Cells with fewer nodes than the maximum are padded with ``-1``.

            Parameters
            ----------
            mesh : pv.UnstructuredGrid

            Returns
            -------
            np.ndarray, shape (n_cells, max_nodes_per_cell), dtype int64
                Empty meshes yield shape ``(0, 0)``.

            Examples
            --------
            ::

                celdas = mesh.extract_cells(mask)
                conec  = SAM.Backpack.cell_connectivity_in_order(celdas)
                # conec[i] are the node ids of celdas' cell i, into
                # celdas.points
            """
            n_cells = int(mesh.n_cells)
            if n_cells == 0:
                return np.zeros((0, 0), dtype=np.int64)

            offsets = np.asarray(mesh.offset, dtype=np.int64)
            conn = np.asarray(mesh.cell_connectivity, dtype=np.int64)

            sizes = np.diff(offsets)
            if sizes.shape[0] != n_cells:
                raise ValueError(
                    f"Unexpected VTK offset array: {sizes.shape[0]} cell "
                    f"sizes for {n_cells} cells."
                )

            max_nodes = int(sizes.max())
            out = np.full((n_cells, max_nodes), -1, dtype=np.int64)

            # Vectorised scatter: build the column index of every entry of
            # the flat connectivity array, then place them in one go.
            col = np.arange(conn.shape[0], dtype=np.int64) - np.repeat(
                offsets[:-1], sizes
            )
            row = np.repeat(np.arange(n_cells, dtype=np.int64), sizes)
            out[row, col] = conn
            return out

        @staticmethod
        def ensure_cell_data(mesh: pv.UnstructuredGrid) -> pv.UnstructuredGrid:
            """
            Convert all point_data arrays to cell_data if the mesh only has
            point data.

            Parameters
            ----------
            mesh : pv.UnstructuredGrid

            Returns
            -------
            pv.UnstructuredGrid: Mesh with cell_data guaranteed.
            """
            if mesh.point_data:
                converted = mesh.point_data_to_cell_data()
                for name, arr in converted.cell_data.items():
                    if name not in mesh.cell_data:
                        mesh.cell_data[name] = arr
            return mesh

        @staticmethod
        def create_tensors_from_h5(file_path: str, stage: int = 0) -> dict:
            """
            Read back a file written by ``CODASets.save_to_h5``.

            Each top-level group is a CADGroup. Its geometry datasets
            (``Coord``, ``NodeCoord``, ``FlCc``, ``Conec``, ``eltype``,
            ``cellOrder``, ``pointOrder``, whichever are present), its
            ``Aux`` arrays and the variables of ``stage`` are returned with
            the in-memory ``data_dict`` layout: scalars ``(n_points,
            n_cases)``, vectors ``(n_dim, n_points, n_cases)`` (the file
            stores them transposed). Files with the older
            ``<group>/Mesh/{Coord, idx_sort}`` layout are read too.

            Parameters
            ----------
            file_path : str
                Path to the .h5 file.
            stage : int
                Stage whose variables are loaded. Default 0.

            Returns
            -------
            dict keyed by CADGroup name; each value has the geometry keys
            found, ``'Aux'`` (if any) and ``'Vars'`` (``{name: array}`` of
            that stage, empty if the stage is not in the file). ``'flcc'``
            is kept as an alias of ``'FlCc'``.

            Examples
            --------
            ::

                db.sets.save_to_h5('/out/base.h5')
                groups = SAM.Backpack.create_tensors_from_h5('/out/base.h5', stage=1)
                groups['CADGroup_3']['Vars']['BoundaryValues_CoefPressure'].shape
            """
            geometry = ("Coord", "NodeCoord", "FlCc", "Conec", "eltype",
                        "cellOrder", "pointOrder", "idx_sort")
            results = {}
            with h5py.File(file_path, 'r') as hf:
                for cad_key in hf:
                    if cad_key == "sim_metadata":
                        continue
                    cg = hf[cad_key]
                    out = {}
                    src = cg["Mesh"] if "Mesh" in cg else cg      # old layout
                    for k in geometry:
                        if k in src:
                            out[k] = src[k][()]
                        elif k in cg:
                            out[k] = cg[k][()]
                    if "FlCc" in out:
                        out["flcc"] = out["FlCc"]
                    if "Aux" in cg:
                        out["Aux"] = {k: cg["Aux"][k][()] for k in cg["Aux"]}

                    vars_dict = {}
                    sg = cg["Vars"].get(str(stage)) if "Vars" in cg else None
                    if sg is not None:
                        for name, obj in sg.items():
                            if isinstance(obj, h5py.Dataset):          # old: flat
                                vars_dict[name] = obj[()]
                                continue
                            for vname in obj:                          # Scalars/…
                                arr = obj[vname][()]
                                vars_dict[vname] = (
                                    arr.T if arr.ndim == 2
                                    else np.transpose(arr, (2, 1, 0))
                                )
                    out["Vars"] = vars_dict
                    results[cad_key] = out
            return results

        @staticmethod
        def get_df_from_csv(files_list: list) -> pd.DataFrame:
            """
            Read one or more CODA-format CSV monitor files into a single
            DataFrame.

            The files must use the CODA two-line header format (comment line
            followed by quoted column names).

            Parameters
            ----------
            files_list : list[str]
                Paths to the CSV files.

            Returns
            -------
            pd.DataFrame: Concatenated data with an additional 'total_iter'
                counter column prepended.

            Examples
            --------
            ::

                df = SAM.Backpack.get_df_from_csv([
                    'output_0__monitors_TimeIntegration.dat'
                ])
            """
            dfs = []
            for file_path in files_list:
                with open(file_path, 'r') as fh:
                    fh.readline()
                    header_line = fh.readline()
                col_names = [
                    n.replace('"', '')
                    for n in re.findall(r'"(.*?")', header_line)
                ]
                df = pd.read_csv(
                    file_path,
                    sep=r"\s+",
                    skiprows=2,
                    names=col_names,
                    dtype=np.float64,
                )
                dfs.append(df)

            df = pd.concat(dfs, ignore_index=True)
            df_iter = pd.DataFrame(
                {"total_iter": np.arange(df.shape[0])}
            )
            return pd.concat([df_iter, df], axis=1)

        # -- HORSES3D helpers (MESH *.h5 prioritario + .hsol header+lazy) -----

        @staticmethod
        def read_horses_mesh_h5(path: str) -> dict:
            """
            Read a HORSES3D high-order mesh (Hopr/PyHOPE HDF5).

            Only the ``MESH/*.h5`` file declared in the ``.control`` is
            read here — never ``.bmesh`` / ``.pmesh`` / ``.hmesh`` /
            ``.cgns`` / ``.msh``, which are post-solver artefacts.

            Parameters
            ----------
            path : str
                Absolute path to the ``MESH/*.h5`` file.

            Returns
            -------
            dict with keys:
                'Coord' (n_nodes,3) float64 — high-order nodes as stored
                ('NodeCoords'), kept verbatim (no dedup to unique nodes,
                no averaging to cell centres),
                'GlobalNodeIDs', 'ElemInfo', 'ElemCounter', 'SideInfo',
                'BCNames', 'BCType', 'attrs' (root attrs incl. Ngeo,
                nElems, nNodes, nUniqueNodes).

            Examples
            --------
            ::

                m = SAM.Backpack.read_horses_mesh_h5('MESH/my_esphere_v2g2_mesh.h5')
                print(m['Coord'].shape, m['attrs']['Ngeo'])
            """
            if not os.path.isfile(path):
                raise FileNotFoundError(
                    f"HORSES3D mesh file not found: {path}"
                )
            out = {}
            with h5py.File(path, 'r') as hf:
                for key in (
                    'NodeCoords', 'GlobalNodeIDs', 'ElemInfo',
                    'ElemCounter', 'SideInfo', 'BCNames', 'BCType',
                ):
                    if key in hf:
                        ds = hf[key]
                        vals = ds[()]
                        if isinstance(vals, bytes):
                            out[key] = vals
                        else:
                            try:
                                out[key] = np.asarray(vals)
                            except Exception:
                                out[key] = vals
                out['attrs'] = dict(hf.attrs)
            if 'NodeCoords' not in out:
                raise KeyError(
                    f"'NodeCoords' not found in HORSES3D mesh file: {path}"
                )
            out['Coord'] = np.asarray(out['NodeCoords'], dtype=np.float64)
            if out['Coord'].ndim != 2 or out['Coord'].shape[1] != 3:
                raise ValueError(
                    f"Unexpected NodeCoords shape {out['Coord'].shape} "
                    f"in {path}; expected (n_nodes, 3)."
                )
            return out

        @staticmethod
        def horses_expected_vars(flow_equations=None) -> list:
            """
            Conservative variable names expected in a HORSES3D ``.hsol``.

            The ``.hsol`` Fortran binary carries no variable-name header,
            so names are inferred from the ``flow_equations`` control
            parameter instead of parsed from disk.

            Parameters
            ----------
            flow_equations : str or None
                E.g. ``'NS'`` / ``'Euler'``. Case-insensitive.

            Returns
            -------
            list[str]
                ``['rho','rhou','rhov','rhow','rhoE']`` for NS/Euler,
                ``[]`` when unknown.
            """
            if flow_equations is None:
                return []
            tag = str(flow_equations).strip().lower()
            if tag in ('ns', 'navier-stokes', 'navier_stokes', 'euler'):
                return ['rho', 'rhou', 'rhov', 'rhow', 'rhoE']
            return []

        @staticmethod
        def read_horses_hsol_header(path: str) -> dict:
            """
            Lightweight header probe of a HORSES3D ``.hsol`` file.

            ``.hsol`` is a stream binary (not HDF5) and solution snapshots
            can be numerous and large, so this reads only the 204-byte
            header and the end marker (``solver_tools.horses3d.read_header``),
            never the field data.

            Parameters
            ----------
            path : str
                Absolute path to the declared ``RESULTS/*.hsol`` file
                (never a timestamped ``*_<iter>.hsol`` snapshot).

            Returns
            -------
            dict with keys:
                'path', 'size_bytes', 'mtime', 'format'
                (``'horses-hsol-binary'``), 'is_hdf5' (False),
                'magic_head' (first 8 bytes), and from the header:
                'file_type', 'node_type', 'n_elements', 'iteration',
                'time', 'refs' (reference values) and 'complete' (the
                file ends with the end marker 99).

            Raises
            ------
            FileNotFoundError
                If the file does not exist on disk.
            ValueError
                If the file is not a HORSES3D binary file.

            Examples
            --------
            ::

                h = SAM.Backpack.read_horses_hsol_header(
                    '/case/RESULTS/esfera_g2p2.hsol')
                h['n_elements'], h['iteration'], h['complete']
            """
            if not os.path.isfile(path):
                raise FileNotFoundError(
                    f"HORSES3D solution file not found: {path}"
                )
            from ..solver_tools.horses3d import read_header   # light, numpy only

            st = os.stat(path)
            with open(path, 'rb') as fh:
                magic = fh.read(8)
            hdr = read_header(path)
            return {
                'path':       path,
                'size_bytes': st.st_size,
                'mtime':      st.st_mtime,
                'format':     'horses-hsol-binary',
                'is_hdf5':    False,
                'magic_head': magic,
                'file_type':  hdr.file_type,
                'node_type':  hdr.node_type,
                'n_elements': hdr.n_elements,
                'iteration':  hdr.iteration,
                'time':       hdr.time,
                'refs':       dict(hdr.refs),
                'complete':   hdr.complete,
            }

        class HorsesLazyField:
            """
            Lazy placeholder for one HORSES3D ``.hsol`` variable.

            Stored in ``data_dict[key]['Vars'][str(p)][var]`` instead of
            a dense ``(n_points, n_cases)`` array so that
            ``extract_outputs`` stays cheap over numerous LES snapshots.
            Call :meth:`load` to materialise the field once a validated
            Fortran-binary parser exists in SAM.
            """

            def __init__(
                self, name: str, path: str, p: int, case: str,
                n_points: int, flow_equations: Optional[str] = None,
            ) -> None:
                """Identify one lazy HORSES3D field (no data is read)."""
                self.name = name
                self.path = path
                self.p = int(p)
                self.case = case
                self.n_points = int(n_points)
                self.flow_equations = flow_equations

            @property
            def shape(self):
                """Declared shape ``(n_points,)`` for one case."""
                return (self.n_points,)

            def load(self) -> np.ndarray:
                """Materialise the field. Declared but not implemented.

                Raises
                ------
                NotImplementedError
                    Always. SAM has no validated Fortran-binary ``.hsol``
                    reader yet, so only header metadata is available. Use
                    :meth:`SAM.Backpack.read_horses_hsol_header` for what
                    can be known without reading the data.
                """
                raise NotImplementedError(
                    f"HORSES3D .hsol field parsing not yet implemented "
                    f"(var='{self.name}', case='{self.case}', p={self.p}, "
                    f"file='{self.path}'). No validated Fortran-binary "
                    f".hsol reader exists in SAM yet; header metadata "
                    f"only. See SAM.Backpack.read_horses_hsol_header."
                )

            def __repr__(self) -> str:
                return (
                    f"<HorsesLazyField {self.name!r} case={self.case!r} "
                    f"p={self.p} n_points={self.n_points} "
                    f"file={os.path.basename(self.path)!r}>"
                )

        @staticmethod
        def _fornberg_weights(x, x0, m):
            """
            Compute finite-difference weights using Fornberg's algorithm.

            Parameters
            ----------
            x : (n,) tensor
                Stencil coordinates.
            x0 : float
                Evaluation point.
            m : int
                Maximum derivative order.

            Returns
            -------
            c : tensor (m+1,n)
                c[k,j] are weights for the k-th derivative.
            """

            n = len(x)
            c = torch.zeros((m + 1, n), dtype=torch.float64, device=x.device)

            c1 = 1.0
            c4 = x[0] - x0
            c[0, 0] = 1.0

            for i in range(1, n):

                mn = min(i, m)

                c2 = 1.0
                c5 = c4
                c4 = x[i] - x0

                for j in range(i):

                    c3 = x[i] - x[j]
                    c2 *= c3

                    if j == i - 1:

                        for k in range(mn, 0, -1):

                            c[k, i] = (
                                c1
                                * (
                                    k * c[k - 1, i - 1]
                                    - c5 * c[k, i - 1]
                                )
                                / c2
                            )

                        c[0, i] = -c1 * c5 * c[0, i - 1] / c2

                    for k in range(mn, 0, -1):

                        c[k, j] = (
                            (c4 * c[k, j] - k * c[k - 1, j])
                            / c3
                        )

                    c[0, j] = c4 * c[0, j] / c3

                c1 = c2

            return c
        
    # =========================================================================
    # WEAPONS
    # =========================================================================
    class Weapons:
        """
        Geometry and field operations on unstructured point clouds.

        The name covers four unrelated jobs that share one trait: they
        all work on raw arrays of points and values, with no knowledge of
        the database they came from.

        Ordering
            CFD surface extractions arrive unordered, which makes a
            derivative along the surface meaningless. ``sort_by_centroid``,
            ``sort_lexsort``, ``sort_closed_curve_by_kdtree`` and
            ``sort_points_by_hull_projection`` produce the index order
            that makes the point sequence follow the geometry; which one
            to pick depends on whether the curve is closed and how
            irregular the sampling is.
        Derivatives
            ``surface_derivative`` for first and second derivatives along
            a surface, ``finite_diff_derivative`` and
            ``finite_diff_derivative_Fornberg`` for arbitrarily spaced
            nodes, and ``compute_3dgrad_greengauss`` (with
            ``build_element_neighbors``) for a volume Green-Gauss
            gradient.
        Clustering
            ``GMM`` fits a Gaussian mixture, optionally running a BIC/AIC
            sweep to choose the number of components, and writes out the
            figures and tables.
        Interpolation
            The private ``_interpolate_*`` kernels (IDW, KD-tree IDW,
            ``griddata``, PyVista) are the engines behind
            ``sets.interpolate_msh2msh`` and ``sets.interpolate_vol2surf``.
            Call them through ``sets``, not directly.

        Notes
        -----
        Some methods take and return ``torch`` tensors and others numpy
        arrays; check each signature. Every method is a
        ``@staticmethod``.
        """

        @staticmethod
        def sort_by_centroid(points: np.ndarray):
            """
            Sort an unordered point cloud by polar angle around its centroid,
            computed via PCA on the 2-D principal plane.

            Falls back to lexsort when the second principal component is
            negligible (degenerate / collinear point sets).

            Parameters
            ----------
            points : np.ndarray, shape (N, D)

            Returns
            -------
            sorted_points : np.ndarray, shape (N, D)
            order : np.ndarray[int32], shape (N,)

            Examples
            --------
            ::

                pts_sorted, idx = SAM.Weapons.sort_by_centroid(pts)
            """
            centroid = points.mean(axis=0)
            shifted  = points - centroid
            N, D = shifted.shape

            try:
                _, s, vt = np.linalg.svd(shifted, full_matrices=False)
            except np.linalg.LinAlgError:
                idx = np.lexsort(
                    tuple(points[:, i] for i in reversed(range(D)))
                )
                return points[idx], idx.astype(np.int32)

            if s.size < 2 or s[1] < 1e-8 * max(s[0], 1.0):
                idx = np.lexsort(
                    tuple(points[:, i] for i in reversed(range(D)))
                )
                return points[idx], idx.astype(np.int32)

            proj = shifted @ vt[:2].T
            idx  = np.argsort(np.arctan2(proj[:, 1], proj[:, 0]))
            return points[idx], idx.astype(np.int32)

        @staticmethod
        def sort_lexsort(points: np.ndarray):
            """
            Sort points lexicographically: the **first** column is the
            primary key, ties are broken by the second, and so on (x, then
            y, then z).

            Parameters
            ----------
            points : np.ndarray, shape (N, D)

            Returns
            -------
            sorted_points : np.ndarray, shape (N, D)
            order : np.ndarray[int], shape (N,)
            """
            idx = np.lexsort(
                tuple(points[:, i] for i in reversed(range(points.shape[1])))
            )
            return points[idx], idx

        @staticmethod
        def sort_closed_curve_by_kdtree(
            points: np.ndarray,
            k: int = 10,
            start_index: int = None,
            alpha: float = 0.7,
        ):
            """
            Order points sampled on a closed 1-D curve (2-D or 3-D) using a
            nearest-neighbour chain with smoothed tangent guidance.

            Parameters
            ----------
            points : np.ndarray, shape (N, D)
            k : int
                Number of nearest neighbours. Recommended 8–12. Default 10.
            start_index : int or None
                Starting point index. If None, the point most isolated from
                its neighbours is used.
            alpha : float
                Tangent smoothing weight in [0, 1]. Higher values preserve
                direction more strongly. Default 0.7.

            Returns
            -------
            ordered_points : np.ndarray, shape (N, D)
            order : np.ndarray[int], shape (N,)

            Examples
            --------
            ::

                pts_ord, idx = SAM.Weapons.sort_closed_curve_by_kdtree(
                    airfoil_pts, k=10, alpha=0.8
                )
            """
            from scipy.spatial import KDTree

            points = np.asarray(points)
            N = len(points)
            if N < 3:
                return points.copy(), np.arange(N)

            tree = KDTree(points)
            _, neighbors = tree.query(points, k=min(k, N))

            if start_index is None:
                mean_dist = np.mean(
                    np.linalg.norm(
                        points[neighbors[:, 1:]] - points[:, None], axis=2
                    ),
                    axis=1,
                )
                current = int(np.argmax(mean_dist))
            else:
                current = int(start_index)

            visited = np.zeros(N, dtype=bool)
            order   = np.empty(N, dtype=int)

            def unit(v):
                n = np.linalg.norm(v)
                return v / n if n > 0 else v

            visited[current] = True
            order[0] = current

            nxt = min(
                neighbors[current][1:],
                key=lambda j: np.linalg.norm(points[j] - points[current]),
            )
            prev_dir = unit(points[nxt] - points[current])
            current  = nxt
            visited[current] = True
            order[1] = current

            for i in range(2, N):
                candidates = [
                    j for j in neighbors[current]
                    if not visited[j] and j != current
                ]
                if not candidates:
                    remaining = np.where(~visited)[0]
                    dists = np.linalg.norm(
                        points[remaining] - points[current], axis=1
                    )
                    nxt = remaining[np.argmin(dists)]
                else:
                    def cost(j):
                        v = unit(points[j] - points[current])
                        dot = np.dot(v, prev_dir)
                        if dot < 0.0:
                            return np.inf
                        return (
                            np.arccos(np.clip(dot, -1.0, 1.0))
                            + 0.2 * np.linalg.norm(points[j] - points[current])
                        )
                    nxt = min(candidates, key=cost)

                new_dir  = unit(points[nxt] - points[current])
                prev_dir = unit(alpha * prev_dir + (1 - alpha) * new_dir)
                current  = nxt
                visited[current] = True
                order[i] = current

            order = SAM.Weapons._reinsert_stragglers(points, order, tree)
            return points[order], order

        @staticmethod
        def _reinsert_stragglers(points, order, tree, jump: float = 3.0):
            """Repair a nearest-neighbour chain that broke.

            When the chain runs out of unvisited neighbours it jumps to the
            nearest unvisited point, so the points it skipped end up at the
            tail. The chain is cut at its first step longer than ``jump``
            times the median step, and every point after the cut is
            inserted where it lengthens the closed curve the least (among
            the edges next to its nearest chain points).
            """
            pts = np.asarray(points)
            steps = np.linalg.norm(np.diff(pts[order], axis=0), axis=1)
            if steps.size == 0:
                return order
            long_ = np.where(steps > jump * np.median(steps))[0]
            if long_.size == 0:
                return order
            cut = int(long_[0]) + 1
            chain = list(order[:cut])
            in_chain = np.zeros(len(pts), dtype=bool)
            in_chain[chain] = True
            k = min(16, len(pts))
            for p in order[cut:]:
                _, near = tree.query(pts[p], k=k)
                best, best_cost = None, np.inf
                for q in np.atleast_1d(near):
                    if not in_chain[q]:
                        continue
                    i = chain.index(q)
                    for a, b, pos in ((chain[i - 1], q, i), (q, chain[(i + 1) % len(chain)], i + 1)):
                        cost = (np.linalg.norm(pts[a] - pts[p])
                                + np.linalg.norm(pts[p] - pts[b])
                                - np.linalg.norm(pts[a] - pts[b]))
                        if cost < best_cost:
                            best, best_cost = pos, cost
                if best is None:
                    chain.append(p)
                else:
                    chain.insert(best, p)
                in_chain[p] = True
            return np.asarray(chain, dtype=int)

        @staticmethod
        def sort_points_by_hull_projection(points: np.ndarray, alpha: float = 1.5):
            """
            Order all points by projecting them onto the concave hull of the
            point cloud and sorting by curvilinear abscissa.

            Parameters
            ----------
            points : np.ndarray, shape (N, 2)
            alpha : float
                Circumradius threshold for the concave-hull algorithm.
                Smaller values produce tighter hulls. Default 1.5.

            Returns
            -------
            ordered_points : np.ndarray, shape (N, 2)
            order : np.ndarray[int], shape (N,)
            """
            from scipy.spatial import Delaunay   # deferred: only used here

            def _concave_hull_indices(pts: np.ndarray, a: float) -> np.ndarray:
                tri = Delaunay(pts)
                edge_count = {}
                for simplex in tri.simplices:
                    for i, j in [(0, 1), (1, 2), (2, 0)]:
                        p1 = pts[simplex[i]]
                        p2 = pts[simplex[j]]
                        p3 = pts[simplex[3 - i - j]]
                        ab = np.linalg.norm(p1 - p2)
                        bc = np.linalg.norm(p2 - p3)
                        ca = np.linalg.norm(p3 - p1)
                        s = (ab + bc + ca) / 2.0
                        area = max(s * (s - ab) * (s - bc) * (s - ca), 0.0)
                        if area == 0.0:
                            continue
                        R = ab * bc * ca / (4.0 * np.sqrt(area))
                        if R < a:
                            edge = tuple(sorted((simplex[i], simplex[j])))
                            edge_count[edge] = edge_count.get(edge, 0) + 1

                bnd = [e for e, c in edge_count.items() if c == 1]
                adj = {}
                for i, j in bnd:
                    adj.setdefault(i, []).append(j)
                    adj.setdefault(j, []).append(i)

                start = min(adj, key=lambda i: pts[i, 0])
                path, prev, cur = [start], None, start
                while True:
                    nbrs = adj[cur]
                    nxt = nbrs[0] if nbrs[0] != prev else nbrs[1]
                    if nxt == start:
                        break
                    path.append(nxt)
                    prev, cur = cur, nxt
                path.append(start)
                return np.array(path)

            hull_idx = _concave_hull_indices(points, alpha)
            hull_pts = points[hull_idx]
            s_proj = SAM.Weapons._project_on_polyline(points, hull_pts)

            order = np.argsort(s_proj)
            return points[order], order

        @staticmethod
        def _project_on_polyline(points: np.ndarray, line: np.ndarray) -> np.ndarray:
            """Arc length, along the polyline ``line``, of the closest point
            to each of ``points`` (vectorised in blocks of points)."""
            diffs = np.diff(line, axis=0)
            seg_len = np.linalg.norm(diffs, axis=1)
            s_line = np.concatenate(([0.0], np.cumsum(seg_len)))
            denom = np.einsum('ij,ij->i', diffs, diffs)
            ok = denom > 0
            A, AB = line[:-1][ok], diffs[ok]
            denom, s0, L = denom[ok], s_line[:-1][ok], seg_len[ok]
            s_proj = np.zeros(len(points))
            block = max(1, int(2e6 // max(len(A), 1)))
            for i0 in range(0, len(points), block):
                P = points[i0:i0 + block, None, :]                       # (b, 1, d)
                t = np.clip(np.einsum('bmd,md->bm', P - A, AB) / denom, 0.0, 1.0)
                d = np.linalg.norm(P - (A + t[..., None] * AB), axis=2)   # (b, m)
                j = np.argmin(d, axis=1)
                s_proj[i0:i0 + block] = s0[j] + t[np.arange(len(j)), j] * L[j]
            return s_proj

        @staticmethod
        def surface_derivative(
            X,
            f,
            order: int = 1,
            min_ds: float = 1e-6,
            stencil_width: int = 1,
            poly_order: int = None,
        ):
            """
            Compute first- or second-order derivatives of a scalar field
            with respect to the arc length of a discrete curve or surface
            contour.

            Two differentiation modes are available based on ``stencil_width``:

            * ``stencil_width == 1``: standard finite-difference gradients
              via ``numpy.gradient`` / ``torch.gradient`` (O(h²) central).
            * ``stencil_width > 1``: local polynomial regression (Savitzky-
              Golay style) evaluated analytically at the local centre, which
              reduces sensitivity to noise and handles irregular spacing.

            Parameters
            ----------
            X : np.ndarray or torch.Tensor, shape (N, D)
                Ordered point coordinates defining the curve.
            f : np.ndarray or torch.Tensor
                Scalar field evaluated at the curve points.
                * 1-D ``(N,)``        – single snapshot, returns 1-D derivative.
                * 2-D ``(N, ncases)`` – multiple snapshots, returns 2-D derivative.
            order : int
                Derivative order.  1 = first, 2 = second. Default 1.
            min_ds : float
                Minimum arc-length increment; points closer than this are
                removed to avoid division-by-zero. Default 1e-6.
            stencil_width : int
                Half-width of the local polynomial neighbourhood.
                ``stencil_width=1`` activates finite differences.
                Default 1.
            poly_order : int or None
                Degree of the local polynomial (only used when
                ``stencil_width > 1``).  Must satisfy
                ``order ≤ poly_order ≤ 2 × stencil_width``.
                If None, set to ``min(max(order, 2), 2×stencil_width)``.

            Returns
            -------
            np.ndarray or torch.Tensor matching the dtype and device of *f*.

            Examples
            --------
            ::

                # First derivative of Cp along arc length (numpy)
                dCp_ds = SAM.Weapons.surface_derivative(coords, Cp)

                # Second derivative with local polynomial smoothing
                d2Cp_ds2 = SAM.Weapons.surface_derivative(
                    coords, Cp, order=2, stencil_width=5, poly_order=3
                )
            """
            max_poly = 2 * stencil_width
            min_poly = max(order, 1)

            if poly_order is None:
                poly_order = min(max(min_poly, 2), max_poly)
            else:
                if poly_order < min_poly:
                    raise ValueError(
                        f"poly_order={poly_order} must be >= order={order}."
                    )
                if poly_order > max_poly:
                    raise ValueError(
                        f"poly_order={poly_order} exceeds maximum "
                        f"{max_poly} for stencil_width={stencil_width}."
                    )

            use_ls = stencil_width > 1

            def _arc(Xa, is_torch):
                if is_torch:
                    dX = Xa[1:] - Xa[:-1]
                    ds = torch.sqrt(torch.sum(dX**2, dim=1))
                    ds = torch.clamp(ds, min=min_ds)

                    s = torch.zeros(
                        Xa.shape[0],
                        dtype=torch.float64,
                        device=Xa.device,
                    )
                    s[1:] = torch.cumsum(ds, dim=0)

                else:
                    dX = Xa[1:] - Xa[:-1]
                    ds = np.sqrt(np.sum(dX**2, axis=1))
                    ds = np.maximum(ds, min_ds)

                    s = np.zeros(Xa.shape[0], dtype=np.float64)
                    s[1:] = np.cumsum(ds)

                return s

            def _ls_np(s_arr, f_col, sw, pord, dord):

                N = len(s_arr)
                out = np.zeros(N)

                for i in range(N):

                    lo = max(0, i - sw)
                    hi = min(N - 1, i + sw)

                    s_loc = s_arr[lo:hi + 1] - s_arr[i]
                    y = f_col[lo:hi + 1]

                    # Número de puntos disponibles
                    npts = len(s_loc)

                    # Reducir automáticamente el grado si hace falta
                    degree = min(pord, npts - 1)

                    # Escalado local para mejorar el condicionamiento
                    scale = np.max(np.abs(s_loc))

                    if scale < min_ds:
                        scale = 1.0

                    s_scaled = s_loc / scale

                    coeffs = np.polyfit(s_scaled, y, degree)

                    p = np.poly1d(coeffs)

                    out[i] = p.deriv(dord)(0.0) / scale**dord

                return out

            def _ls_torch(s_arr, f_col, sw, pord, dord):
                return torch.tensor(
                    _ls_np(s_arr.cpu().numpy(), f_col.cpu().numpy(), sw, pord, dord),
                    dtype=torch.float64, device=s_arr.device,
                )

            is_torch = torch.is_tensor(X)

            if is_torch:
                X = X.to(torch.float64)
                f = f.to(torch.float64)
                squeeze = f.ndim == 1
                if squeeze:
                    f = f[:, None]
                
                s = _arc(X, True)

                if not use_ls:
                    df = torch.gradient(f, spacing=(s,), dim=0)[0]
                    if order == 1:
                        return df.squeeze() if squeeze else df
                    d2f = torch.gradient(df, spacing=(s,), dim=0)[0]
                    return d2f.squeeze() if squeeze else d2f
                else:
                    nc = f.shape[1]
                    fn = _ls_torch
                    if order == 1:
                        out = torch.stack(
                            [fn(s, f[:, c], stencil_width, poly_order, 1)
                             for c in range(nc)], dim=1
                        )
                    else:
                        out = torch.stack(
                            [fn(s, f[:, c], stencil_width, poly_order, 2)
                             for c in range(nc)], dim=1
                        )
                    return out.squeeze() if squeeze else out

            else:
                X = np.asarray(X, dtype=np.float64)
                f = np.asarray(f, dtype=np.float64)
                squeeze = f.ndim == 1
                if squeeze:
                    f = f[:, None]
                
                s = _arc(X, False)

                if not use_ls:
                    df = np.gradient(f, s, axis=0)
                    if order == 1:
                        return df.squeeze() if squeeze else df
                    d2f = np.gradient(df, s, axis=0)
                    return d2f.squeeze() if squeeze else d2f
                else:
                    nc = f.shape[1]
                    if order == 1:
                        out = np.stack(
                            [_ls_np(s, f[:, c], stencil_width, poly_order, 1)
                             for c in range(nc)], axis=1
                        )
                    else:
                        out = np.stack(
                            [_ls_np(s, f[:, c], stencil_width, poly_order, 2)
                             for c in range(nc)], axis=1
                        )
                    return out.squeeze() if squeeze else out

        @staticmethod
        def finite_diff_derivative(
            X: torch.Tensor,
            f: torch.Tensor,
            order: int = 1,
        ) -> torch.Tensor:
            """
            Compute the *n*-th order derivative of *f* with respect to each
            spatial dimension in *X* using finite differences.

            Interior points use the three-point formula for uneven spacing
            and boundary points second-order one-sided formulas, so the
            first derivative is second-order accurate on any grid (sorted
            along each dimension). ``order >= 2`` starts from the three-point
            second derivative for uneven spacing (first-order accurate on an
            irregular grid, second on an even one; the two end values copy
            their neighbour) and applies the first derivative for the rest.

            Parameters
            ----------
            X : torch.Tensor, shape (N, D)
                Independent variable coordinates.
            f : torch.Tensor, shape (N,)
                Scalar field values.
            order : int
                Derivative order (≥ 1). Default 1.

            Returns
            -------
            torch.Tensor, shape (N, D)
                Derivatives with respect to each coordinate dimension.

            Examples
            --------
            ::

                grad = SAM.Weapons.finite_diff_derivative(coords, cp, order=1)
            """
            if order < 1:
                raise ValueError("order must be >= 1.")

            X = X.to(torch.float64)
            f = f.to(torch.float64)
            N, D = X.shape
            derivs = torch.zeros((N, D), dtype=torch.float64, device=X.device)
            eps = 1e-14

            for d in range(D):
                xd = X[:, d]
                g  = f.clone()
                n_first = order
                if order >= 2:
                    # Second derivative straight from the three-point formula
                    # for uneven spacing (first order on any grid, second on an
                    # even one); differentiating a first derivative twice does
                    # not converge on irregular nodes. Ends copy their neighbour.
                    hm = (xd[1:-1] - xd[:-2])
                    hp = (xd[2:] - xd[1:-1])
                    hm = torch.where(hm.abs() < eps, torch.full_like(hm, eps), hm)
                    hp = torch.where(hp.abs() < eps, torch.full_like(hp, eps), hp)
                    g2 = torch.zeros_like(g)
                    g2[1:-1] = 2.0 * (
                        hm * g[2:] - (hm + hp) * g[1:-1] + hp * g[:-2]
                    ) / (hm * hp * (hm + hp))
                    g2[0], g2[-1] = g2[1], g2[-2]
                    g = g2
                    n_first = order - 2
                for _ in range(n_first):
                    new_g = torch.zeros_like(g)
                    # Three-point formula for uneven spacing (second order on
                    # any grid; it reduces to (g[i+1]-g[i-1])/(2h) when even).
                    hm = (xd[1:-1] - xd[:-2])
                    hp = (xd[2:] - xd[1:-1])
                    hm = torch.where(hm.abs() < eps, torch.full_like(hm, eps), hm)
                    hp = torch.where(hp.abs() < eps, torch.full_like(hp, eps), hp)
                    new_g[1:-1] = (
                        hm ** 2 * g[2:] - hp ** 2 * g[:-2]
                        + (hp ** 2 - hm ** 2) * g[1:-1]
                    ) / (hm * hp * (hm + hp))

                    # Second-order one-sided at left boundary
                    h0 = (xd[1] - xd[0]).clamp(min=eps)
                    h1 = (xd[2] - xd[0]).clamp(min=eps)
                    new_g[0] = (
                        -g[2] * h0 ** 2
                        + g[1] * h1 ** 2
                        - g[0] * (h1 ** 2 - h0 ** 2)
                    ) / (h0 * h1 * (h1 - h0))

                    # Second-order one-sided at right boundary
                    hm1 = (xd[-1] - xd[-2]).clamp(min=eps)
                    hm2 = (xd[-1] - xd[-3]).clamp(min=eps)
                    new_g[-1] = (
                        g[-3] * hm1 ** 2
                        - g[-2] * hm2 ** 2
                        + g[-1] * (hm2 ** 2 - hm1 ** 2)
                    ) / (hm1 * hm2 * (hm2 - hm1))

                    g = new_g
                derivs[:, d] = g

            return derivs

        @staticmethod
        def finite_diff_derivative_Fornberg(
            X,
            f,
            order=1,
            stencil_width=2,
        ):
            """
            Finite differences on arbitrarily spaced nodes using
            Fornberg weights.

            Parameters
            ----------
            X : (N,D)
            f : (N,)
            order : int
            stencil_width : int

                Number of neighbours on each side.

                stencil_width=2

                -> 5-point stencil

                stencil_width=3

                -> 7-point stencil

            """

            X = X.to(torch.float64)
            f = f.to(torch.float64)

            N, D = X.shape

            deriv = torch.zeros((N, D),
                                dtype=torch.float64,
                                device=X.device)

            for d in range(D):

                xd = X[:, d]

                for i in range(N):

                    lo = max(0, i - stencil_width)
                    hi = min(N, i + stencil_width + 1)

                    # if close to boundary enlarge on opposite side

                    if hi - lo < 2 * stencil_width + 1:

                        if lo == 0:
                            hi = min(N, 2 * stencil_width + 1)

                        if hi == N:
                            lo = max(0, N - (2 * stencil_width + 1))

                    xs = xd[lo:hi]

                    weights = SAM.Backpack._fornberg_weights(xs, xd[i], order)

                    deriv[i, d] = torch.dot(
                        weights[order],
                        f[lo:hi],
                    )

            return deriv

        @staticmethod
        def build_element_neighbors(
            connectivity: torch.Tensor,
        ) -> torch.Tensor:
            """
            Build a face-neighbour table for a triangular mesh.

            Parameters
            ----------
            connectivity : torch.Tensor, shape (Ne, 3)
                Triangle vertex indices.

            Returns
            -------
            torch.Tensor, shape (Ne, 3)
                ``neighbors[e, f]`` is the index of the element sharing face
                *f* with element *e*, or ``-1`` for boundary faces.
            """
            Ne = connectivity.shape[0]
            neighbors = torch.full((Ne, 3), -1, dtype=torch.long)

            edges = torch.stack([
                connectivity[:, [0, 1]],
                connectivity[:, [1, 2]],
                connectivity[:, [2, 0]],
            ], dim=1)
            edges_sorted, _ = edges.sort(dim=2)
            edges_flat = edges_sorted.view(-1, 2)
            elem_ids = torch.arange(Ne).repeat_interleave(3)
            face_ids = torch.arange(3).repeat(Ne)

            edge_dict = {}
            for e, f, edge in zip(
                elem_ids.tolist(), face_ids.tolist(), edges_flat.tolist()
            ):
                key = tuple(edge)
                if key in edge_dict:
                    e2, f2 = edge_dict[key]
                    neighbors[e, f] = e2
                    neighbors[e2, f2] = e
                else:
                    edge_dict[key] = (e, f)

            return neighbors

        @staticmethod
        def compute_3dgrad_greengauss(
            nodes: torch.Tensor,
            connectivity: torch.Tensor,
            neighbors: torch.Tensor,
            tensor_out: torch.Tensor,
            var_index: int = 0,
            chunk_size: int = 8,
            export_vtk: bool = False,
            vtk_filename: str = "grad.vtu",
            device: torch.device = None,
        ) -> torch.Tensor:
            """
            Compute the Green-Gauss gradient of a scalar field defined at
            triangle cell centres.

            ``grad_e = (1 / A_e) * sum_f phi_f * n_f * L_f`` over the three
            edges, with ``n_f`` the outward unit normal in the plane of the
            triangle, ``L_f`` the edge length and ``phi_f`` the mean of the
            two cells sharing the edge (the cell's own value on boundary
            edges). The result lies in the plane of each triangle (the
            surface gradient). It is exact for a linear field on interior
            cells of a regular mesh; boundary cells are first order.

            Parameters
            ----------
            nodes : torch.Tensor, shape (Nv, 3)
                Vertex coordinates.
            connectivity : torch.Tensor, shape (Ne, 3)
                Triangle connectivity.
            neighbors : torch.Tensor, shape (Ne, 3)
                Neighbour table from ``build_element_neighbors``.
            tensor_out : torch.Tensor, shape (Ne, Nc, n_vars)
                Field data at element centres.
            var_index : int
                Which variable channel to differentiate. Default 0.
            chunk_size : int
                Cases processed per batch (memory/speed trade-off). Default 8.
            export_vtk : bool
                If True, writes a ``<vtk_filename>`` VTK file with the field
                and its gradient.
            vtk_filename : str
                Output VTK filename. Default 'grad.vtu'.
            device : torch.device or None
                Compute device. Defaults to tensor_out's device.

            Returns
            -------
            torch.Tensor, shape (Ne, Nc, 3): gradient vector per element
                per case.
            """
            if device is None:
                device = tensor_out.device

            dtype = torch.float32
            nodes        = nodes.to(device=device, dtype=dtype)
            connectivity = connectivity.to(device=device).long()
            neighbors    = neighbors.to(device=device)
            tensor_out   = tensor_out.to(device=device, dtype=dtype)

            cp_elem = tensor_out[:, :, var_index]
            Ne, Nc  = cp_elem.shape

            tri = nodes[connectivity]
            v0, v1, v2 = tri[:, 0], tri[:, 1], tri[:, 2]
            normal_elem = torch.cross(v1 - v0, v2 - v0, dim=1)
            normal_elem = normal_elem / torch.linalg.norm(
                normal_elem, dim=1, keepdim=True
            )

            # Outward unit normal of each edge, in the plane of the triangle:
            # walking the edges in vertex order, e x n points away from the
            # element (n x e would point inwards).
            edges = [(v0, v1), (v1, v2), (v2, v0)]
            face_normals, face_lengths = [], []
            for a, b in edges:
                e = b - a
                L = torch.linalg.norm(e, dim=1)
                face_normals.append(
                    torch.cross(e, normal_elem, dim=1)
                    / L[:, None].clamp_min(1e-14)
                )
                face_lengths.append(L)

            area = 0.5 * torch.linalg.norm(
                torch.cross(v1 - v0, v2 - v0, dim=1), dim=1
            )

            grad_chunks = []
            for c0 in range(0, Nc, chunk_size):
                c1   = min(c0 + chunk_size, Nc)
                grad = torch.zeros((Ne, c1 - c0, 3), device=device, dtype=dtype)
                cp_c = cp_elem[:, c0:c1]

                for f_idx in range(3):
                    nb   = neighbors[:, f_idx]
                    cp_nb = torch.where(
                        nb[:, None] >= 0,
                        cp_elem[nb, c0:c1],
                        cp_c,
                    )
                    cp_face = 0.5 * (cp_c + cp_nb)
                    grad += (
                        cp_face[:, :, None]
                        * face_normals[f_idx][:, None, :]
                        * face_lengths[f_idx][:, None, None]
                    )

                grad /= area[:, None, None].clamp_min(1e-14)
                grad_chunks.append(grad.cpu())

            grad = torch.cat(grad_chunks, dim=1)

            if export_vtk:
                pts  = nodes.cpu().numpy()
                cells = np.hstack([
                    np.full((Ne, 1), 3), connectivity.cpu().numpy()
                ]).astype(np.int64)
                celltypes = np.full(Ne, pv.CellType.TRIANGLE, dtype=np.uint8)
                mesh = pv.UnstructuredGrid(cells, celltypes, pts)
                for k in range(cp_elem.shape[-1]):
                    mesh.cell_data[f"x_{k}"]      = cp_elem[:, k].cpu().numpy()
                    mesh.cell_data[f"grad_x_{k}"] = grad[:, k, :].numpy()
                mesh.save(vtk_filename)

            return grad

        @staticmethod
        def GMM(
            df_data: pd.DataFrame,
            BIC_study: bool = False,
            groupby: Union[str, list, tuple] = None,
            nclusters: int = 2,
            features: list = None,
            save_pictures: bool = True,
            folder_to_save: str = './GMM_study/',
            format_to_save: Optional[Literal['csv', 'hdf', 'pkl']] = 'csv',
            n_components_range: range = range(1, 7),
            random_state: int = 42,
            return_metrics_table: bool = False,
            plot_global_analysis: bool = True,
            verbose: bool = False,
            **kwargs,
        ) -> Union[pd.DataFrame, tuple]:
            """
            Apply Gaussian Mixture Model (GMM) clustering with optional
            BIC/AIC model-selection study.

            Parameters
            ----------
            df_data : pd.DataFrame
                Input data.  Must contain all columns listed in *features*.
            BIC_study : bool
                If True, fit GMMs for each number of components in
                *n_components_range* and record BIC/AIC scores.
            groupby : str, list or None
                Column(s) used to split df_data into independent groups.
                Each group is clustered independently. If None, the entire
                DataFrame is treated as one group.
            nclusters : int
                Number of mixture components for the final model. Default 2.
            features : list[str]
                Feature columns used for clustering. Mandatory.
            save_pictures : bool
                Save BIC curves and scatter plots to *folder_to_save*. The
                global analysis (figures and ``GMM_BIC_AIC_summary.csv``) is
                written only when this is True; nothing is written otherwise.
            folder_to_save : str
                Output directory. Default './GMM_study/'.
            format_to_save : 'csv', 'hdf', 'pkl' or None
                Format for saving df_result (``df_data_complete.*``, plus
                ``df_metrics.csv`` with ``return_metrics_table``) in
                *folder_to_save*, which is created if needed. ``None`` saves
                no table.
            n_components_range : range
                Range of component counts for BIC sweep. Default range(1, 7).
            random_state : int
                Random seed for reproducibility. Default 42.
            return_metrics_table : bool
                If True, returns (df_result, df_metrics) instead of only
                df_result. df_metrics is empty when BIC_study=False.
            plot_global_analysis : bool
                Generate global BIC/AIC boxplots and heatmaps (requires
                BIC_study=True and save_pictures=True; the heatmap also needs
                groupby with two columns).
            verbose : bool
                Print progress information.

            Returns
            -------
            pd.DataFrame or tuple[pd.DataFrame, pd.DataFrame]
                *df_data* augmented with a 'clusters_GMM' column, and
                optionally a metrics DataFrame.

            Examples
            --------
            ::

                df_clustered = SAM.Weapons.GMM(
                    df_data,
                    BIC_study=True,
                    groupby=['AoA', 'Mach'],
                    nclusters=3,
                    features=['x', 'z', 'cp'],
                    verbose=True,
                )
            """
            from sklearn.mixture import GaussianMixture
            from sklearn.decomposition import PCA

            if features is None:
                raise ValueError(
                    "The 'features' list (numerical columns for GMM) "
                    "must be specified."
                )

            if verbose:
                print('\n ── Starting GMM ──────────────────────────────────\n')
                print(f'  Features   : {features}')
                print(f'  N clusters : {nclusters}')
                print(f'  Output dir : {folder_to_save}\n')

            def _group_name(key) -> str:
                """'0.50_1.00' for a tuple of numbers, 'a' for a scalar."""
                if key is None:
                    return "global"
                keys = key if isinstance(key, tuple) else (key,)
                return "_".join(
                    f"{k:.2f}" if isinstance(k, (int, float, np.number)) else str(k)
                    for k in keys
                )

            df_result = df_data.copy()
            df_result["clusters_GMM"] = -1

            if save_pictures:
                os.makedirs(
                    os.path.join(folder_to_save, 'pictures_case'), exist_ok=True
                )

            group_iter = (
                df_result.groupby(groupby)
                if groupby is not None
                else [(None, df_result)]
            )

            # Deferred: scikit-learn costs ~0.85 s and GMM is the only
            # method in SAM that needs it.
            from sklearn.preprocessing import StandardScaler

            metrics_records = []

            for group_key, grp in group_iter:
                if verbose and hasattr(group_iter, "set_postfix"):
                    group_iter.set_postfix(case=group_key)

                X = StandardScaler().fit_transform(grp[features].values)

                if X.shape[0] < nclusters:
                    print(
                        f"[WARN] Group {group_key}: {X.shape[0]} samples "
                        f"< {nclusters} clusters. Skipping."
                    )
                    continue

                if BIC_study:
                    bics, aics = [], []
                    for n in n_components_range:
                        gmm_test = GaussianMixture(
                            n_components=n,
                            covariance_type=kwargs.get("covariance_type", "diag"),
                            max_iter=kwargs.get("max_iter", 200),
                            init_params=kwargs.get("init_params", "kmeans"),
                            reg_covar=kwargs.get("reg_covar", 1e-6),
                            random_state=random_state,
                        )
                        try:
                            gmm_test.fit(X)
                            bic_val = gmm_test.bic(X)
                            aic_val = gmm_test.aic(X)
                        except ValueError:
                            bic_val = aic_val = np.inf
                        bics.append(bic_val)
                        aics.append(aic_val)
                        metrics_records.append({
                            "group": group_key,
                            "n_components": n,
                            "BIC": bic_val,
                            "AIC": aic_val,
                        })

                    best_bic_n = n_components_range[np.argmin(bics)]
                    best_aic_n = n_components_range[np.argmin(aics)]
                    df_result.loc[grp.index, "BIC_best_n"] = best_bic_n
                    df_result.loc[grp.index, "AIC_best_n"] = best_aic_n

                gmm_final = GaussianMixture(
                    n_components=nclusters,
                    covariance_type=kwargs.get("covariance_type", "diag"),
                    max_iter=kwargs.get("max_iter", 200),
                    init_params=kwargs.get("init_params", "kmeans"),
                    reg_covar=kwargs.get("reg_covar", 1e-6),
                    random_state=random_state,
                    **{k: v for k, v in kwargs.items()
                       if k not in ("covariance_type", "max_iter",
                                    "init_params", "reg_covar")},
                )
                labels = gmm_final.fit_predict(X)
                df_result.loc[grp.index, "clusters_GMM"] = labels

                if BIC_study and save_pictures:
                    min_bic = min(bics)
                    best_n  = n_components_range[np.argmin(bics)]
                    df_result.loc[grp.index, "BIC_min"]   = min_bic
                    df_result.loc[grp.index, "BIC_opt_n"] = best_n

                    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
                    axes[0].plot(
                        list(n_components_range), bics,
                        marker="o", color="steelblue",
                    )
                    axes[0].set(
                        title=f"BIC ({group_key})" if group_key else "BIC",
                        xlabel="Components", ylabel="BIC",
                    )
                    axes[0].xaxis.set_major_locator(
                        mticker.MaxNLocator(integer=True)
                    )
                    axes[0].grid(True)

                    X_plot = X
                    # X is standardised (zero mean, unit variance).
                    if len(features) == 1:
                        xlabel = f"{features[0]} (standardised)"
                        ylabel = ""
                    elif len(features) == 2:
                        xlabel = f"{features[0]} (standardised)"
                        ylabel = f"{features[1]} (standardised)"
                    elif len(features) > 2:
                        pca    = PCA(n_components=2)
                        X_plot = pca.fit_transform(X)
                        xlabel = (
                            f"PC1 ({pca.explained_variance_ratio_[0]*100:.1f}%)"
                        )
                        ylabel = (
                            f"PC2 ({pca.explained_variance_ratio_[1]*100:.1f}%)"
                        )

                    
                    if len(features) == 1:
                        plt.yticks([])
                        sc = axes[1].scatter(
                            X_plot[:, 0], np.zeros_like(X_plot[:, 0]),
                            c=labels, cmap="viridis", s=30, edgecolor="k",
                        )
                        plt.colorbar(sc, label="Cluster ID")
                        axes[1].set(xlabel=xlabel, ylabel=ylabel)
                        
                    elif len(features) > 1:
                        sc = plt.scatter(
                            X_plot[:, 0], X_plot[:, 1],
                            c=labels, cmap="viridis", s=30, edgecolor="k",
                        )
                        plt.colorbar(sc, label="Cluster ID")
                        plt.xlabel(xlabel)
                        plt.ylabel(ylabel)
                        
                    plt.grid(True)
                    group_str = _group_name(group_key)
                    plt.title(f"GMM Clusters ({group_str})")
                    fig.suptitle(f"GMM Study — Group: {group_str}")
                    plt.savefig(
                        os.path.join(
                            folder_to_save, "pictures_case",
                            f"GMM_{group_str}.png",
                        ),
                        dpi=150, bbox_inches="tight",
                    )
                    plt.close(fig)

            print("GMM clustering completed.")

            df_metrics = pd.DataFrame(metrics_records).replace(
                [np.inf, -np.inf], np.nan
            ) if metrics_records else pd.DataFrame()

            if (
                BIC_study
                and plot_global_analysis
                and save_pictures
                and not df_metrics.empty
            ):
                os.makedirs(folder_to_save, exist_ok=True)
                n_values = sorted(df_metrics["n_components"].unique())
                bic_data = [
                    df_metrics.loc[
                        df_metrics["n_components"] == n, "BIC"
                    ].values
                    for n in n_values
                ]
                aic_data = [
                    df_metrics.loc[
                        df_metrics["n_components"] == n, "AIC"
                    ].values
                    for n in n_values
                ]

                bic_means = np.array([np.mean(b) for b in bic_data])
                aic_means = np.array([np.mean(a) for a in aic_data])
                best_bic_n = n_values[np.argmin(bic_means)]
                best_aic_n = n_values[np.argmin(aic_means)]

                fig, axes = plt.subplots(1, 2, figsize=(13, 5), sharey=False)
                for ax, data, best, color, label in [
                    (axes[0], bic_data, best_bic_n, "steelblue", "BIC"),
                    (axes[1], aic_data, best_aic_n, "orange",    "AIC"),
                ]:
                    ax.boxplot(
                        data, positions=n_values, widths=0.6,
                        patch_artist=True,
                        boxprops=dict(facecolor=color, alpha=0.6),
                        medianprops=dict(color="black", linewidth=2),
                    )
                    ax.axvline(
                        best, color="red", linestyle="--", linewidth=2,
                        label=f"Best mean {label} = {best}",
                    )
                    ax.legend()
                    ax.set(
                        title=f"{label} distribution vs components",
                        xlabel="Components", ylabel=label,
                    )
                    ax.xaxis.set_major_locator(mticker.MaxNLocator(integer=True))
                    ax.grid(True, linestyle="--", alpha=0.4)

                fig.suptitle("Global GMM model selection (BIC / AIC)", fontsize=13)
                plt.tight_layout()
                plt.savefig(
                    os.path.join(folder_to_save, 'global_BIC_AIC_boxplot.png'),
                    dpi=150, bbox_inches="tight",
                )
                plt.show()

                df_summary = (
                    df_metrics.groupby("n_components")
                    .agg({
                        "BIC": ["mean", "median", "std", "min", "max"],
                        "AIC": ["mean", "median", "std", "min", "max"],
                    })
                    .reset_index()
                )
                df_summary.columns = [
                    "n_components",
                    "BIC_mean", "BIC_median", "BIC_std", "BIC_min", "BIC_max",
                    "AIC_mean", "AIC_median", "AIC_std", "AIC_min", "AIC_max",
                ]
                df_summary.to_csv(
                    os.path.join(folder_to_save, "GMM_BIC_AIC_summary.csv"),
                    sep=';', index=False,
                )

                plt.figure(figsize=(6, 4))
                sns.histplot(
                    df_metrics["BIC"], bins=30, kde=True,
                    color="steelblue", alpha=0.7,
                )
                plt.title("Global BIC distribution")
                plt.xlabel("BIC")
                plt.ylabel("Frequency")
                plt.grid(True)
                plt.tight_layout()
                plt.savefig(
                    os.path.join(folder_to_save, 'BIC_distribution.png')
                )
                plt.show()

                if (
                    groupby
                    and isinstance(groupby, (list, tuple))
                    and len(groupby) == 2
                ):
                    df_opt = (
                        df_result
                        .groupby(groupby)[["BIC_best_n"]]
                        .first()
                        .reset_index()
                        .pivot(
                            index=groupby[0],
                            columns=groupby[1],
                            values="BIC_best_n",
                        )
                    )
                    from matplotlib.patches import Patch
                    cluster_vals = np.sort(
                        df_opt.stack().dropna().unique()
                    )
                    boundaries = np.concatenate([
                        cluster_vals - 0.5, [cluster_vals[-1] + 0.5]
                    ])
                    cmap = plt.cm.get_cmap("tab10", len(cluster_vals))
                    norm = mcolors.BoundaryNorm(
                        boundaries=boundaries, ncolors=len(cluster_vals)
                    )

                    plt.figure(figsize=(9, 7))
                    step = max(1, len(df_opt.columns) // 15)
                    ax = sns.heatmap(
                        df_opt, annot=(df_opt.size <= 225), fmt=".0f",
                        cmap=cmap, norm=norm, cbar=False,
                        linewidths=0, annot_kws={"size": 8, "color": "black"},
                    )
                    ax.legend(
                        handles=[
                            Patch(facecolor=cmap(i), edgecolor="black",
                                  label=f"k = {int(k)}")
                            for i, k in enumerate(cluster_vals)
                        ],
                        title="Optimal clusters (BIC)",
                        loc="upper left", bbox_to_anchor=(1.02, 1),
                    )
                    ax.set_xticks(
                        np.arange(0, len(df_opt.columns), step) + 0.5
                    )
                    ax.set_xticklabels(
                        [f"{float(df_opt.columns[i]):.2f}"
                         for i in range(0, len(df_opt.columns), step)],
                        rotation=45, ha="right",
                    )
                    ax.set_yticks(
                        np.arange(0, len(df_opt.index), step) + 0.5
                    )
                    ax.set_yticklabels(
                        [f"{float(df_opt.index[i]):.2f}"
                         for i in range(0, len(df_opt.index), step)],
                        rotation=45, ha="right",
                    )
                    plt.title("Heatmap – Optimal number of clusters (BIC)")
                    plt.xlabel(groupby[1])
                    plt.ylabel(groupby[0])
                    plt.tight_layout()
                    plt.savefig(
                        os.path.join(
                            folder_to_save, 'heatmap_optimal_clusters.png'
                        )
                    )
                    plt.show()

            # ── Save results ─────────────────────────────────────────────────
            if format_to_save is not None:
                os.makedirs(folder_to_save, exist_ok=True)
            if format_to_save is None:
                pass
            elif format_to_save == 'csv':
                df_result.to_csv(
                    os.path.join(folder_to_save, 'df_data_complete.csv'),
                    sep=';', index=True,
                )
            elif format_to_save == 'hdf':
                df_result.to_hdf(
                    os.path.join(folder_to_save, 'df_data_complete.h5'),
                    key=f'df_n_{nclusters}', mode='a', complevel=0, index=True,
                )
            elif format_to_save == 'pkl':
                df_result.to_pickle(
                    os.path.join(folder_to_save, 'df_data_complete.pkl')
                )
            else:
                print(
                    "DataFrame not saved: unsupported format_to_save value."
                )

            if return_metrics_table:
                if not BIC_study:
                    print(
                        "WARNING: df_metrics is empty because BIC_study=False."
                    )
                elif format_to_save is not None:
                    df_metrics.to_csv(
                        os.path.join(folder_to_save, 'df_metrics.csv'),
                        sep=';', index=True,
                    )
                return df_result, df_metrics

            return df_result

        # ── Interpolation helpers ─────────────────────────────────────────────

        @staticmethod
        def _interpolate_idw(
            coord_src: np.ndarray,
            var_src: np.ndarray,
            coord_dst: np.ndarray,
            k: int = 4,
            eps: float = 1e-12,
        ) -> np.ndarray:
            """
            Inverse-distance weighting interpolation (builds KDTree internally).

            Parameters
            ----------
            coord_src : np.ndarray, shape (N_src, D)
            var_src   : np.ndarray, shape (N_src,) or (N_src, n_cols)
            coord_dst : np.ndarray, shape (N_dst, D)
            k : int
                Nearest neighbours. Default 4.
            eps : float
                Stability constant. Default 1e-12.

            Returns
            -------
            np.ndarray, shape (N_dst,) or (N_dst, n_cols)
            """
            from scipy.spatial import cKDTree
            tree = cKDTree(coord_src)
            dist, idx = tree.query(coord_dst, k=k)
            w = 1.0 / (dist + eps)
            w /= w.sum(axis=1, keepdims=True)
            if var_src.ndim == 1:
                return np.sum(w * var_src[idx], axis=1)
            return np.sum(w[..., None] * var_src[idx], axis=1)

        @staticmethod
        def _interpolate_idw_tree(
            tree,
            coord_src: np.ndarray,
            var_src: np.ndarray,
            coord_dst: np.ndarray,
            k: int = 4,
            eps: float = 1e-12,
        ) -> np.ndarray:
            """
            IDW interpolation using a pre-built cKDTree (avoids rebuilding).

            Parameters
            ----------
            tree : scipy.spatial.cKDTree
                KDTree built from coord_src.
            coord_src, var_src, coord_dst, k, eps : see ``_interpolate_idw``.
            """
            dist, idx = tree.query(coord_dst, k=k)
            w = 1.0 / (dist + eps)
            w /= w.sum(axis=1, keepdims=True)
            if var_src.ndim == 1:
                return np.sum(w * var_src[idx], axis=1)
            return np.sum(w[..., None] * var_src[idx], axis=1)

        @staticmethod
        def _interpolate_griddata(
            coord_src: np.ndarray,
            var_src: np.ndarray,
            coord_dst: np.ndarray,
            method: str = "linear",
        ) -> np.ndarray:
            """
            Scattered data interpolation via ``scipy.interpolate.griddata``.

            Parameters
            ----------
            coord_src : np.ndarray, shape (N_src, D)
            var_src   : np.ndarray, shape (N_src,) or (N_src, n_cols)
            coord_dst : np.ndarray, shape (N_dst, D)
            method : str
                Interpolation method passed to griddata.  Default 'linear'.
            """
            from scipy.interpolate import griddata
            return griddata(coord_src, var_src, coord_dst, method=method)

        @staticmethod
        def _build_pyvista_grid(
            coord: np.ndarray,
            conec: np.ndarray,
        ) -> pv.UnstructuredGrid:
            """
            Build a PyVista tetrahedral UnstructuredGrid.

            Parameters
            ----------
            coord : np.ndarray, shape (N, 3)
            conec : np.ndarray, shape (Ne, 4)  – tetrahedra connectivity

            Returns
            -------
            pv.UnstructuredGrid
            """
            n_cells = conec.shape[0]
            cells = np.hstack([
                np.full((n_cells, 1), 4), conec
            ]).astype(np.int64).ravel()
            celltypes = np.full(n_cells, pv.CellType.TETRA, dtype=np.uint8)
            return pv.UnstructuredGrid(cells, celltypes, coord)

        @staticmethod
        def _interpolate_pyvista(
            coord_src: np.ndarray,
            conec_src: np.ndarray,
            var_src_stack: np.ndarray,
            coord_dst: np.ndarray,
            conec_dst: np.ndarray,
        ) -> np.ndarray:
            """
            Mesh-to-mesh interpolation using PyVista's ``sample`` probe.

            Parameters
            ----------
            coord_src, conec_src : source mesh geometry.
            var_src_stack        : np.ndarray, shape (N_src, n_cols).
            coord_dst, conec_dst : target mesh geometry.

            Returns
            -------
            np.ndarray, shape (N_dst, n_cols)
            """
            mesh_src = SAM.Weapons._build_pyvista_grid(coord_src, conec_src)
            mesh_dst = SAM.Weapons._build_pyvista_grid(coord_dst, conec_dst)
            mesh_src.cell_data["values"] = var_src_stack
            return mesh_dst.sample(mesh_src).cell_data["values"]

    class DifferentialOperators:
        """
        Gradient, Jacobian and divergence on scattered points, by MLS.

        These operators work on a point cloud with no connectivity: for
        each point a local neighbourhood is gathered, a polynomial is
        fitted to it by moving least squares, and the derivative is read
        off the fitted coefficients. That makes them the tool of choice
        when a mesh is unavailable or unreliable — which is the usual
        situation for an extracted surface or a merged database.

        The three public entry points share the same tuning parameters:
        ``radius`` (neighbourhood size; inferred when omitted),
        ``stencil_width`` (how many neighbours to fit through) and
        ``poly_order`` (degree of the local fit, 2 by default).

        Methods
        -------
        gradient
            Gradient of a scalar field.
        jacobian
            Jacobian of a vector field.
        divergence
            Divergence of a vector field.

        Notes
        -----
        All three build the same MLS operators through the private
        ``_build_gradient_operators``, so computing several of them over
        the same cloud repeats that work; the cost is dominated by the
        neighbour search.

        See Also
        --------
        SAM.Weapons.surface_derivative : derivatives along an ordered surface.
        """

        @staticmethod
        def _polynomial_basis(
            DX,
            poly_order: int = 2,
        ):
            """
            Parameters
            ----------
            DX : ndarray
                shape (nstencil, ndim)

            Returns
            -------
            A : ndarray
                shape (nstencil, nterms)
            """

            ndim = DX.shape[1]

            if poly_order not in (1, 2):
                raise ValueError(
                    "Only poly_order=1 or 2 supported."
                )

            terms = [np.ones(DX.shape[0])]

            terms.extend(
                DX[:, d]
                for d in range(ndim)
            )

            if poly_order == 2:

                terms.extend(
                    DX[:, d] ** 2
                    for d in range(ndim)
                )

                terms.extend(
                    DX[:, i] * DX[:, j]
                    for i in range(ndim)
                    for j in range(i + 1, ndim)
                )

            return np.column_stack(terms)
        
        @staticmethod
        def _build_gradient_operators(
            X,
            radius=None,
            stencil_width=20,
            poly_order=2,
        ):
            """
            Precompute MLS differentiation operators.

            Returns
            -------
            operators : list

                operators[ip]

                shape:
                    (ndim, nstencil)

            neighbors : list
            """

            from scipy.spatial import cKDTree

            X = np.asarray(X)

            npoints, ndim = X.shape

            tree = cKDTree(X)

            operators = []
            neighbors = []

            for ip in range(npoints):

                if radius is not None:

                    idx = tree.query_ball_point(
                        X[ip],
                        r=radius,
                    )

                else:

                    _, idx = tree.query(
                        X[ip],
                        k=min(
                            stencil_width,
                            npoints,
                        ),
                    )

                idx = np.asarray(idx)

                DX = X[idx] - X[ip]

                A = (
                    SAM.DifferentialOperators
                    ._polynomial_basis(
                        DX,
                        poly_order,
                    )
                )

                r = np.linalg.norm(
                    DX,
                    axis=1,
                )

                h = np.max(r) + 1e-12

                w = np.exp(
                    -(r / h) ** 2
                )

                W = np.diag(w)

                ATA = A.T @ W @ A

                P = np.linalg.pinv(ATA) @ A.T @ W

                G = P[1 : 1 + ndim]

                operators.append(G)
                neighbors.append(idx)

            return operators, neighbors

        @staticmethod
        def gradient(
            X,
            f,
            radius=None,
            stencil_width=20,
            poly_order=2,
        ):
            """
            Gradient of scalar field.

            Parameters
            ----------
            f

                shape:
                    (npoints,)

                or

                    (npoints, ncases)

            Returns
            -------
            grad

                shape:
                    (ndim, npoints, ncases)
            """

            X = np.asarray(X)
            f = np.asarray(f)

            if f.ndim == 1:
                f = f[:, None]

            npoints = X.shape[0]
            ncases = f.shape[1]
            ndim = X.shape[1]

            operators, neighbors = (
                SAM.DifferentialOperators
                ._build_gradient_operators(
                    X,
                    radius,
                    stencil_width,
                    poly_order,
                )
            )

            grad = np.empty(
                (
                    ndim,
                    npoints,
                    ncases,
                ),
                dtype=f.dtype,
            )

            for ip in range(npoints):

                idx = neighbors[ip]

                G = operators[ip]

                grad[:, ip, :] = (
                    G @ f[idx]
                )

            return grad

        @staticmethod
        def jacobian(
            X,
            U,
            radius=None,
            stencil_width=20,
            poly_order=2,
        ):
            """
            Parameters
            ----------
            U

                shape:
                    (ncomponents,
                    npoints,
                    ncases)

            Returns
            -------
            J

                shape:
                    (ncomponents,
                    ndim,
                    npoints,
                    ncases)
            """

            X = np.asarray(X)
            U = np.asarray(U)

            ncomponents = U.shape[0]
            ndim = X.shape[1]
            npoints = U.shape[1]
            ncases = U.shape[2]

            J = np.empty(
                (
                    ncomponents,
                    ndim,
                    npoints,
                    ncases,
                ),
                dtype=U.dtype,
            )

            for icomp in range(ncomponents):

                J[icomp] = (
                    SAM.DifferentialOperators
                    .gradient(
                        X,
                        U[icomp],
                        radius,
                        stencil_width,
                        poly_order,
                    )
                )

            return J
        
        @staticmethod
        def divergence(
            X,
            U,
            radius=None,
            stencil_width=20,
            poly_order=2,
        ):
            """
            Parameters
            ----------
            U

                shape:
                    (ndim,
                    npoints,
                    ncases)

            Returns
            -------
            div

                shape:
                    (npoints,
                    ncases)
            """

            X = np.asarray(X)
            U = np.asarray(U)

            ndim = X.shape[1]

            if U.shape[0] != ndim:

                raise ValueError(
                    f"Expected {ndim} components, "
                    f"got {U.shape[0]}"
                )

            J = (
                SAM.DifferentialOperators
                .jacobian(
                    X,
                    U,
                    radius,
                    stencil_width,
                    poly_order,
                )
            )

            div = np.zeros(
                (
                    U.shape[1],
                    U.shape[2],
                ),
                dtype=U.dtype,
            )

            for d in range(ndim):

                div += J[d, d]

            return div

    # =========================================================================
    # DICT VISUALIZER
    # =========================================================================
    class DictVisualizer:
        """
        Inspect deeply nested dictionaries without drowning in arrays.

        ``data_dict`` nests CAD groups, stages and variables several
        levels deep, and its leaves are large arrays and DataFrames.
        These helpers walk the structure and replace each leaf with a
        one-line description of its type and shape, so the shape of the
        whole becomes readable.

        Methods
        -------
        rich_tree
            Print as a tree. This is what ``FRODO.summary_data`` calls.
        pretty_print
            Indented text, with a depth limit and optional file output.
        plot_graph
            Render as a directed graph via networkx.

        Examples
        --------
        ::

            SAM.DictVisualizer.rich_tree(db.data_dict)
            db.summary_data()                      # the same thing
            SAM.DictVisualizer.pretty_print(db.data_dict, depth=3)
        """

        @staticmethod
        def _simplify(obj):
            """Describe one leaf value as a short type-and-shape string.

            Arrays, tensors, DataFrames and meshes are summarised rather
            than rendered; anything else is returned unchanged.
            """
            if isinstance(obj, torch.Tensor):
                return f"Torch Tensor(shape={tuple(obj.shape)}, dtype={obj.dtype})"
            elif isinstance(obj, np.ndarray):
                return f"Numpy Array(shape={tuple(obj.shape)}, dtype={obj.dtype})"
            elif isinstance(obj, pd.DataFrame):
                return f"DataFrame(shape={obj.shape}, cols={list(obj.columns)})"
            elif isinstance(obj, pd.Series):
                return f"Series(len={len(obj)}, dtype={obj.dtype})"
            elif isinstance(obj, pv.UnstructuredGrid):
                return (
                    f"UnstructuredGrid("
                    f"points={obj.points.shape}, cells={obj.cells.shape})"
                )
            elif isinstance(obj, pv.pyvista_ndarray):
                return f"PyVistaArray(shape={obj.shape}, dtype={obj.dtype})"
            elif isinstance(obj, set):
                return {SAM.DictVisualizer._simplify(v) for v in obj}
            elif isinstance(obj, dict):
                return {
                    k: SAM.DictVisualizer._simplify(v) for k, v in obj.items()
                }
            elif isinstance(obj, list):
                return [SAM.DictVisualizer._simplify(v) for v in obj]
            return str(obj)

        @staticmethod
        def pretty_print(d: dict, depth: int = 2, output_file: str = None):
            """
            Pretty-print a (possibly nested) dictionary, replacing large
            arrays with concise shape/dtype summaries.

            Parameters
            ----------
            d : dict
            depth : int
                pprint depth. Default 2.
            output_file : str or None
                If given, write to file instead of printing to stdout.
            """
            from pprint import pformat
            formatted = pformat(SAM.DictVisualizer._simplify(d), depth=depth)
            if not output_file:
                print(formatted)
            else:
                with open(output_file, "w", encoding="utf-8") as fh:
                    fh.write(formatted)

        @staticmethod
        def rich_tree(d: dict):
            """
            Print a nested dictionary as a Rich tree in the terminal.

            Parameters
            ----------
            d : dict
            """
            from rich.tree import Tree
            from rich.console import Console

            def build(data, node):
                for k, v in data.items():
                    branch = node.add(str(k))
                    if isinstance(v, dict):
                        build(v, branch)
                    else:
                        branch.add(str(v))

            root = Tree("root")
            build(SAM.DictVisualizer._simplify(d), root)
            Console().print(root)

        @staticmethod
        def plot_graph(d: dict, figsize: tuple = (8, 6), max_label: int = 25):
            """
            Render a nested dictionary as a tree with networkx.

            Every key and every leaf value is its own node, identified by its
            path in the dictionary, so equal texts in different branches stay
            apart. The layout is a tree (one row per level, leaves in
            order), the same on every call.

            Parameters
            ----------
            d : dict
            figsize : tuple
                Figure size. Default ``(8, 6)``.
            max_label : int
                Labels longer than this are cut with ``…``. Default 25.

            Returns
            -------
            matplotlib.figure.Figure
            """
            import networkx as nx

            G = nx.DiGraph()
            labels, depth = {}, {}

            def short(text):
                text = str(text)
                return text if len(text) <= max_label else text[:max_label - 1] + "…"

            def add(data, parent, level):
                for k, v in data.items():
                    node = parent + (str(k),)
                    G.add_node(node)
                    labels[node], depth[node] = short(k), level
                    if parent:
                        G.add_edge(parent, node)
                    if isinstance(v, dict):
                        add(v, node, level + 1)
                    else:
                        leaf = node + ("=",)
                        G.add_edge(node, leaf)
                        labels[leaf], depth[leaf] = short(v), level + 1

            add(SAM.DictVisualizer._simplify(d), (), 0)

            # Tree layout: leaves spread in visit order, parents centred.
            pos, next_x = {}, [0]

            def place(node):
                kids = list(G.successors(node))
                if not kids:
                    pos[node] = (next_x[0], -depth[node])
                    next_x[0] += 1
                else:
                    xs = [place(k) for k in kids]
                    pos[node] = (sum(xs) / len(xs), -depth[node])
                return pos[node][0]

            for root in [n for n in G.nodes if G.in_degree(n) == 0]:
                place(root)

            fig = plt.figure(figsize=figsize)
            nx.draw(
                G, pos, labels=labels, font_size=8,
                node_size=1200, node_color="lightblue", arrows=False,
            )
            plt.show()
            return fig
