from importlib import import_module
from os import getenv


def wrf_kernel(fortran, rust_name=None):
    """Select a WRF kernel for the current verification mode."""
    backend = getenv("EASYCLIMATE_WRF_BACKEND", "fortran")
    if backend == "fortran":
        return fortran
    if backend != "rust":
        raise ValueError("EASYCLIMATE_WRF_BACKEND must be 'fortran' or 'rust'")
    if rust_name is None:
        raise NotImplementedError(f"WRF Rust kernel unavailable: {fortran.__name__}")

    module_name = "easyclimate_rust._easyclimate_rust"
    try:
        module = import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name not in ("easyclimate_rust", module_name):
            raise
        raise NotImplementedError(
            f"WRF Rust kernel unavailable: {rust_name}"
        ) from error
    kernel = getattr(module, rust_name, None)
    if kernel is None:
        raise NotImplementedError(f"WRF Rust kernel unavailable: {rust_name}")
    return kernel
