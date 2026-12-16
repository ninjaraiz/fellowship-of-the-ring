from setuptools import setup, find_packages

setup(
    name="fellowship-of-the-ring",
    version="1.0",
    description="Python toolkit for CFD-driven aerodynamics: meshes, solver runs and monitoring, sampling, data reading and surrogate models.",
    url="https://github.com/ninjaraiz/fellowship-of-the-ring",
    project_urls={"Documentation": "https://ninjaraiz.github.io/fellowship-of-the-ring/"},
    license="MIT",
    license_files=["LICENSE"],
    classifiers=["Programming Language :: Python :: 3"],
    packages=find_packages(),
    package_data={
        "FotR.solver_tools": ["coda_monitor.html", "horses3d_monitor.html",
                              "horses2plt_batch.slurm"],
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