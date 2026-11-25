from setuptools import setup, find_packages

setup(
    name="fellowship-of-the-ring",
    version="1.0",
    packages=find_packages(),
    package_data={
        "FotR.solver_tools": ["coda_monitor.html", "horses2plt_batch.slurm"],
        "FotR.characters.legolas": [
            "viewer.html",
            "static/three/*",
            "static/three/addons/controls/*",
        ],
    },
    install_requires=[
        "numpy",
        "torch",
        "pandas",
        "matplotlib",
        "scipy",
        "meshio",
        "pyvista",
        "h5py"
    ],
)