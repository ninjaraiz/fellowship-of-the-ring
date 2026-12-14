"""
gandalf.py
==========
GANDALF facade: case generation for CODA simulation databases.

The real logic lives in :mod:`FotR.characters.rings` (one ring per mesh
policy, same scheme as the FRODO format registries).  This class keeps
the historical ``GANDALF(root_dir, eq_type, num_stages, ...)`` API
working unchanged by delegating every attribute to the selected ring
(default ``'coda'``: one shared mesh, i.e. the original behaviour).
"""

import copy
from typing import Optional

from ..earendils_light import EarendilsLight
from .rings import RING_REGISTRY


class GANDALF:
    """
    GANDALF: Great Algorithm to Navigate Design spaces And Launch Flows —
    case definition and SLURM launching.

    Parameters
    ----------
    root_dir : str
        Dataset root directory.
    eq_type : str
        ``'euler'`` or ``'rans'``.
    num_stages : int
        Number of solver stages (required).
    ring : str
        Case-generation ring: ``'coda'`` (single shared mesh, default),
        ``'coda_single'`` (one mesh per case via ``mesh_paths``) or
        ``'horses3d'`` (HORSES3D, one mesh and a ``p`` ladder; it ignores
        ``eq_type`` and ``num_stages``).
        Keyword-only; historical positional calls are unaffected.
    **kwargs
        Forwarded to the ring (see :class:`BaseRing`).

    All other attributes and methods are served by the ring itself
    (``define_cases``, ``generate_folders``, ``assign_jobs``,
    ``submit_cases``, ``recover_pending_jobs``, …), except ``Backpack``,
    which is only available as ``BaseRing.Backpack`` and is deliberately
    not delegated.
    Attribute writes (except ``_ring`` itself) are forwarded to the
    ring, so the facade and the ring never diverge.

    Examples
    --------
    ::

        from FotR import GANDALF

        gdf = GANDALF('/data/TIFON/rans5', eq_type='rans', num_stages=2,
                      version='flowsimulator2024', ring='coda')

    Because everything is forwarded, which class a call lands on depends
    on the ``ring`` chosen above, and the two rings take different
    arguments. Ask the object rather than scrolling back::

        gdf.some_light('generate_folders')   # which ring, and its signature

    ``Backpack`` is the one name that is never forwarded, so looking it
    up on the facade fails; the search finds where it really lives::

        GANDALF.some_light('isa_atmosphere')  # BaseRing.Backpack.isa_atmosphere

    See Also
    --------
    FotR.earendils_light.EarendilsLight : what ``some_light`` resolves to.
    """

    #: Attributes never served from the ring (stay on BaseRing only).
    _NON_DELEGATED = frozenset({'Backpack'})

    #: The single sub-object everything is forwarded to; Eärendil's Light
    #: walks it so ``gdf.some_light('define_cases')`` names the real ring.
    _LIGHT_DELEGATES = ('_ring',)

    light = EarendilsLight(__name__)

    some_light = light.shortcut()

    def __init__(
        self,
        root_dir: str,
        eq_type: str = "rans",
        num_stages: Optional[int] = None,
        **kwargs
    ) -> None:
        """Create the facade over the selected ring (default ``'coda'``).

        Parameters
        ----------
        root_dir : str
            Dataset root directory, forwarded to the ring.
        eq_type : str, optional
            ``'euler'`` or ``'rans'``. Default ``'rans'``.
        num_stages : int
            Number of solver stages. Required by the ring.
        **kwargs
            ``ring`` selects the generation policy: ``'coda'`` (one
            shared mesh, the default), ``'coda_single'`` (one mesh per
            case) or ``'horses3d'``. It is popped here; **everything else is forwarded
            verbatim to the ring constructor**, where only ``version``
            is read.

        Raises
        ------
        ValueError
            If *ring* is not a key of ``RING_REGISTRY``, if *eq_type* is
            invalid, or if *num_stages* is missing.

        Examples
        --------
        ::

            from FotR import GANDALF

            gdf = GANDALF(
                '/data/TIFON/rans5',
                eq_type='rans', num_stages=2,
                version='flowsimulator2024', ring='coda',
            )
        """
        # Same positional order as the historical API; the ring is an
        # optional keyword so old calls keep working unchanged.
        ring = kwargs.pop('ring', 'coda')
        ring_cls = RING_REGISTRY.get(ring)
        if ring_cls is None:
            raise ValueError(
                f"Ring '{ring}' is not supported. "
                f"Available rings: {list(RING_REGISTRY)}"
            )
        object.__setattr__(self, '_ring', ring_cls(
            root_dir=root_dir, eq_type=eq_type,
            num_stages=num_stages, **kwargs
        ))

    # ── Transparent delegation ──────────────────────────────────────────

    def __getattr__(self, name):
        """Delegate everything (except dunders and Backpack) to the ring.

        The facade owns almost nothing: ``define_cases``,
        ``define_geom_file``, ``add_param``, ``compute_param``,
        ``generate_folders``, ``assign_jobs``, ``submit_cases``,
        ``recover_pending_jobs`` and every data attribute
        (``df_cases``, ``case_tensor``, ``array_ptos``, ``root_dir``, …)
        are served by the ring, so a GANDALF behaves like the ring it
        wraps.

        Parameters
        ----------
        name : str
            Attribute being looked up.

        Returns
        -------
        object
            The attribute taken from the active ring.

        Raises
        ------
        AttributeError
            If *name* is a dunder, if it is listed in
            ``_NON_DELEGATED``, if there is no active ring, or if the
            ring itself does not have it.

        Notes
        -----
        ``_NON_DELEGATED`` currently holds exactly one name,
        ``'Backpack'``, so ``gdf.Backpack`` raises ``AttributeError``
        by design — reach it as ``BaseRing.Backpack`` instead. Note
        that ``GANDALF.Backpack`` (on the **class**) fails for a
        different reason: ``__getattr__`` only runs for instances, so
        that lookup never reaches this method and Python reports
        ``type object 'GANDALF' has no attribute 'Backpack'``.
        """
        if name.startswith('__') or name in type(self)._NON_DELEGATED:
            raise AttributeError(
                f"'{type(self).__name__}' object has no attribute '{name}'"
            )
        try:
            ring = object.__getattribute__(self, '_ring')
        except AttributeError:
            raise AttributeError(
                f"'{type(self).__name__}' has no active ring "
                f"(no attribute '{name}')"
            )
        try:
            return getattr(ring, name)
        except AttributeError:
            raise AttributeError(
                f"'{type(self).__name__}' object has no attribute '{name}'"
            )

    def __setattr__(self, name, value):
        """Forward writes to the ring, except the ring itself."""
        if name == '_ring' or '_ring' not in self.__dict__:
            object.__setattr__(self, name, value)
        else:
            setattr(self._ring, name, value)

    def __delattr__(self, name):
        """Forward deletions to the ring, except the ring itself."""
        if name == '_ring' or '_ring' not in self.__dict__:
            object.__delattr__(self, name)
        else:
            delattr(self._ring, name)

    def __dir__(self):
        """Expose the ring's attributes for tab-completion and help()."""
        names = set(super().__dir__())
        try:
            names.update(
                n for n in dir(object.__getattribute__(self, '_ring'))
                if n not in type(self)._NON_DELEGATED
            )
        except AttributeError:
            pass
        return sorted(names)

    def __str__(self) -> str:
        try:
            ring = object.__getattribute__(self, '_ring')
        except AttributeError:
            return "GANDALF(no active ring)"
        return f"GANDALF(ring={type(ring).__name__})"

    def __repr__(self) -> str:
        return self.__str__()

    # ── Copy / pickle support (never alias the ring) ────────────────────

    def __copy__(self):
        cls = type(self)
        new = cls.__new__(cls)
        object.__setattr__(new, '_ring', copy.copy(
            object.__getattribute__(self, '_ring')
        ))
        return new

    def __deepcopy__(self, memo):
        cls = type(self)
        new = cls.__new__(cls)
        object.__setattr__(new, '_ring', copy.deepcopy(
            object.__getattribute__(self, '_ring'), memo
        ))
        memo[id(self)] = new
        return new

    def __getstate__(self):
        return {'_ring': object.__getattribute__(self, '_ring')}

    def __setstate__(self, state):
        object.__setattr__(self, '_ring', state['_ring'])
