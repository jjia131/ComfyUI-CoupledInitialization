import sys
import unittest
from types import ModuleType
from unittest.mock import patch

import torch

from coupled_initialization.samplers import sample_coupled_er_sde


def native_noise_sampler(x, seed):
    generator = torch.Generator().manual_seed(seed)
    return lambda sigma, sigma_next: torch.randn(x.shape, dtype=x.dtype, generator=generator)


def sample_step_noises(model, x, sigmas, extra_args, callback, disable, noise_sampler):
    draw = noise_sampler or native_noise_sampler(x, extra_args["seed"])
    return [draw(sigma, sigma_next) for sigma, sigma_next in zip(sigmas[:-1], sigmas[1:])]


class ERSDENoiseTests(unittest.TestCase):
    def setUp(self):
        sampling = ModuleType("comfy.k_diffusion.sampling")
        sampling.default_noise_sampler = native_noise_sampler
        sampling.sample_er_sde = sample_step_noises
        patcher = patch.dict(sys.modules, {"comfy.k_diffusion.sampling": sampling})
        patcher.start()
        self.addCleanup(patcher.stop)

    def sample(self, batch, strength):
        x = torch.zeros(batch, 4, 16, 16)
        return sample_coupled_er_sde(
            None, x, (3, 2, 1, 0), extra_args={"seed": 538271}, strength=strength,
        )

    def test_each_step_uses_a_fresh_antithetic_pair(self):
        native = self.sample(2, 0)
        coupled = self.sample(2, 1)
        repeated = self.sample(2, 1)
        for baseline, pair, replay in zip(native, coupled, repeated):
            self.assertTrue(torch.equal(baseline[0], pair[0]))
            self.assertTrue(torch.equal(pair[0], -pair[1]))
            self.assertTrue(torch.equal(pair, replay))
        self.assertFalse(torch.equal(coupled[0][0], coupled[1][0]))

    def test_three_samples_sum_to_zero_at_each_step(self):
        for baseline, coupled in zip(self.sample(3, 0), self.sample(3, 1)):
            self.assertTrue(torch.equal(baseline[0], coupled[0]))
            torch.testing.assert_close(coupled.sum(dim=0), torch.zeros_like(coupled[0]), atol=1e-6, rtol=0)

    def test_single_sample_matches_native_noise(self):
        for baseline, coupled in zip(self.sample(1, 0), self.sample(1, 1)):
            self.assertTrue(torch.equal(baseline, coupled))
