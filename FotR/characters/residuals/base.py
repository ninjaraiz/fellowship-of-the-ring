"""
residuals/base.py
=================
Abstract base class that every FRODO Residuals class must implement.

Responsibility
--------------
A Residuals class works on an already-parsed FRODO instance and provides:

* Access to solver residual files (convergence monitoring).
* Extraction of integral metrics (lift, drag, …) over the last N iterations.
* Visualisation helpers for residual maps and state plots.

All methods receive the FRODO instance at construction (``self.db``).

How to implement a new Residuals class
---------------------------------------
::

    # residuals/my_format.py
    from .base import BaseResiduals
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from ..frodo import FRODO

    class MyFormatResiduals(BaseResiduals):

        def __init__(self, db: 'FRODO'):
            super().__init__(db)

        def get_all_final_residuals(self, **kwargs):
            ...

Then register it in ``residuals/__init__.py``::

    from .my_format import MyFormatResiduals
    RESIDUALS_REGISTRY['MY_FORMAT'] = MyFormatResiduals
"""

from abc import ABC, abstractmethod
from typing import Optional, TYPE_CHECKING, Union

import os
import warnings

import numpy as np
import pandas as pd

if TYPE_CHECKING:
    from ..frodo import FRODO


class BaseResiduals(ABC):
    """
    Abstract base class for all FRODO Residuals classes.

    Subclasses must implement ``get_all_final_residuals``.

    Attributes
    ----------
    db : FRODO
        Reference to the parent FRODO instance.
    """

    def __init__(self, db: 'FRODO') -> None:
        """
        Parameters
        ----------
        db : FRODO
            The parent FRODO instance that owns this Residuals object.
        """
        self.db = db

    # ── Abstract interface ────────────────────────────────────────────────────

    @abstractmethod
    def get_all_final_residuals(
        self,
        stage: Union[list, tuple, str] = 'all',
        verbose: bool = False,
        only_finished: bool = True,
        load_in_metadata: bool = True,
    ) -> pd.DataFrame:
        """
        Return a DataFrame with the last residual values for every
        simulation found in ``db.sim_metadata``.

        Parameters
        ----------
        stage : list, tuple or 'all'
            Stages to include. Default 'all'.
        verbose : bool
            Print per-case information. Default False.
        only_finished : bool
            Skip simulations that have not completed all stages.
        load_in_metadata : bool
            If True, save the result to metadata/all_final_residuals.csv.

        Returns
        -------
        pd.DataFrame
            One row per simulation. Columns are residual names followed by
            design variable names.
        """

    # ── Optional hooks ────────────────────────────────────────────────────────

    def summary(self) -> str:
        """Short description of this Residuals object."""
        return (
            f"{type(self).__name__}  |  format: {self.db.format}\n"
            f"  root_dir: {self.db.root_dir}"
        )

    def __repr__(self) -> str:
        return self.summary()

    # ── Shared helpers (same behaviour in every format) ───────────────────

    def _save_final_residuals(
        self,
        df_final: pd.DataFrame,
        load_in_metadata: bool = True,
        filename: str = 'all_final_residuals.csv',
    ) -> pd.DataFrame:
        """Warn-and-return-empty when there is no data, else persist to CSV.

        Shared tail of every ``get_all_final_residuals`` implementation.
        """
        if df_final is None or df_final.empty:
            warnings.warn(
                "No residual data found. Returning empty DataFrame.",
                UserWarning,
            )
            return pd.DataFrame()
        if load_in_metadata:
            os.makedirs(
                os.path.join(self.db.root_dir, 'metadata'), exist_ok=True
            )
            df_final.to_csv(
                os.path.join(self.db.root_dir, 'metadata', filename),
                index=False,
            )
        return df_final

    def _resolve_case_name(
        self,
        case_idx: Optional[int] = None,
        case_name: Optional[str] = None,
    ) -> str:
        """Resolve a case folder name from either selector.

        ``case_name`` takes precedence; otherwise the reader maps
        ``case_idx`` (``case_per_idx`` in CODA, ``_case_name_from_idx``
        in HORSES3D).
        """
        if case_name is not None:
            return case_name
        if case_idx is None:
            raise ValueError("Provide either case_name or case_idx.")
        reader = self.db.reader
        if hasattr(reader, 'case_per_idx'):
            return reader.case_per_idx(case_idx)
        return reader._case_name_from_idx(case_idx)

    @staticmethod
    def _resolve_p(solutions: dict, p: Union[int, str]) -> int:
        """Resolve one polynomial order from a case's solutions dict.

        ``'max'`` picks the highest available ``p``; anything else must
        name an existing entry.
        """
        p_use = max(solutions) if p == 'max' else int(p)
        if p_use not in solutions:
            raise KeyError(
                f"p={p_use} not available. Available: {sorted(solutions)}."
            )
        return p_use

    # =========================================================================
    # Case selection of ``monitor_cases``
    # =========================================================================

    def _monitor_table(self) -> tuple:
        """Table that ``query``, ``'all'`` and DataFrames select from.

        Returns
        -------
        tuple
            ``(DataFrame or None, name of its folder column)``. Default
            ``metadata['df_cases']`` and ``'folder'`` (CODA).
        """
        return self.db.metadata.get('df_cases'), 'folder'

    def _monitor_subset(self, subset: str) -> list:
        """Folders of a subset, in its order (default: CODA rows of
        ``df_cases``)."""
        df, col = self._monitor_table()
        return list(df.iloc[self.db.reader.get_subset(subset)][col])

    def _monitor_folders(self, cases, subset, query) -> list:
        """Folder names selected by ``monitor_cases``, in the order given.

        Exactly one of ``cases``, ``subset`` or ``query`` must be given.
        ``cases`` takes case indices, folder names, a list mixing both, a
        DataFrame with the folder column of :meth:`_monitor_table` (or
        ``folder`` or ``case_idx``) or ``'all'``.
        """
        given = [x is not None for x in (cases, subset, query)]
        if sum(given) != 1:
            raise ValueError(
                "Give exactly one of 'cases', 'subset' or 'query'."
            )
        table, col = self._monitor_table()

        if subset is not None or query is not None:
            if table is None or col not in table.columns:
                raise ValueError(
                    f"No table of cases with a '{col}' column; run "
                    "parse_simulation_dirs() first."
                )
            if subset is not None:
                items = self._monitor_subset(subset)
            else:
                items = list(table.query(query)[col])
        elif isinstance(cases, str) and cases.lower() == 'all':
            items = [f for f in (table[col] if table is not None
                                 and col in table.columns else [])
                     if isinstance(f, str)]
            items += [f for f in self.db.sim_metadata if f not in items]
        elif isinstance(cases, pd.DataFrame):
            for name in (col, 'folder'):
                if name in cases.columns:
                    items = list(cases[name])
                    break
            else:
                if 'case_idx' not in cases.columns:
                    raise ValueError(
                        f"A DataFrame of cases needs a '{col}' or a "
                        "'case_idx' column."
                    )
                items = [int(i) for i in cases['case_idx']]
        elif isinstance(cases, (str, int, np.integer)):
            items = [cases]
        else:
            items = list(cases)

        folders, skipped = [], []
        for item in items:
            if isinstance(item, (int, np.integer)) and not isinstance(item, bool):
                folder = self._resolve_case_name(case_idx=int(item))
            elif isinstance(item, str):
                folder = item
            else:
                skipped.append(item)
                continue
            if folder not in folders:
                folders.append(folder)
        if skipped:
            warnings.warn(
                f"{len(skipped)} case(s) without a folder were skipped "
                "(not generated yet?).",
                UserWarning,
            )
        unknown = [f for f in folders if f not in self.db.sim_metadata]
        if unknown:
            raise ValueError(
                f"Not in db.sim_metadata: {unknown}. Folder names must match "
                "outputs/; run parse_simulation_dirs() if they are new."
            )
        if not folders:
            raise ValueError("No case selected.")
        return folders

    @staticmethod
    def _cycled_colors(n: int, cmap: str = 'turbo'):
        """``n`` visually distinct colors, never repeating.

        Up to 10 series the qualitative ``tab10`` palette is used, which is
        what categorical data wants. Beyond that, cycling it would hand two
        different series the same colour, so a continuous map is sampled
        evenly instead.

        Parameters
        ----------
        n : int
            Number of colors needed.
        cmap : str
            Continuous colormap sampled when ``n > 10``. Default
            ``'turbo'``.

        Returns
        -------
        list
            RGBA tuples, ``n`` of them.

        Examples
        --------
        ::

            colors = BaseResiduals._cycled_colors(len(columns))
        """
        import matplotlib.pyplot as plt
        import numpy as np

        if n <= 0:
            return []
        qualitative = plt.get_cmap('tab10').colors
        if n <= len(qualitative):
            return [qualitative[i] for i in range(n)]
        continuous = plt.get_cmap(cmap)
        return [continuous(v) for v in np.linspace(0.05, 0.95, n)]