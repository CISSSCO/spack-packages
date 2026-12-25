# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMaceTorch(PythonPackage):
    """MACE - Fast and accurate machine learning interatomic potentials with higher order
    equivariant message passing."""

    homepage = "https://github.com/ACEsuit/mace"
    pypi = "mace-torch/mace_torch-0.3.17.tar.gz"
    git = "https://github.com/ACEsuit/mace.git"

    maintainers("CISSSCO")

    license("MIT", checked_by="CISSSCO")

    version("0.3.17", sha256="a316e299f6583f1de4f256b94bc8323954450afa6ea5f1520f13cc4953a84be3")
    version("0.3.16", sha256="5fbc84d319a92ab15e3e686533547a0afd2632261132e31cb0705a4347508935")

    depends_on("python@3.11:", when="@0.3.17:", type=("build", "run"))
    depends_on("python@3.9:", when="@:0.3.16", type=("build", "run"))

    depends_on("py-setuptools@42:", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-torch@2.5:", when="@0.3.17:")
        depends_on("py-torch@1.12:", when="@:0.3.16")
        depends_on("py-e3nn@0.4.4")
        depends_on("py-numpy")
        depends_on("py-opt-einsum")
        depends_on("py-ase")
        depends_on("py-torch-ema")
        depends_on("py-prettytable")
        depends_on("py-matscipy")
        depends_on("py-h5py")
        depends_on("py-torchmetrics")
        depends_on("py-python-hostlist")
        depends_on("py-configargparse")
        depends_on("py-gitpython")
        depends_on("py-pyyaml")
        depends_on("py-tqdm")
        depends_on("py-lmdb")
        depends_on("py-orjson")
        depends_on("py-matplotlib")
        depends_on("py-pandas")

    @property
    def import_modules(self):
        return ["mace"]
