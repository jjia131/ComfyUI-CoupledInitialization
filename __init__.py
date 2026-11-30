"""Coupled Initialization: coupled noise initialization for ComfyUI."""

from .coupled_initialization.nodes import CoupledERSDESampler, CoupledInitialization, SerialEulerSampler

NODE_CLASS_MAPPINGS = {
    "CoupledInitialization": CoupledInitialization,
    "CoupledERSDESampler": CoupledERSDESampler,
    "SerialEulerSampler": SerialEulerSampler,
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "CoupledInitialization": "Coupled Initialization",
    "CoupledERSDESampler": "Coupled ER-SDE Sampler",
    "SerialEulerSampler": "Serial Euler Sampler",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
