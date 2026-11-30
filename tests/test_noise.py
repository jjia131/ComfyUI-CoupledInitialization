import unittest

import torch

from coupled_initialization.noise import couple_noise


class ImageLatentShapeTests(unittest.TestCase):
    def setUp(self):
        generator = torch.Generator().manual_seed(538271)
        self.noise = torch.randn(3, 16, 1, 8, 8, generator=generator)

    def test_single_frame_batch_matches_image_batch(self):
        for strength in (0.0, 0.5, 1.0):
            with self.subTest(strength=strength):
                actual = couple_noise(self.noise, strength)
                expected = couple_noise(self.noise.squeeze(2), strength).unsqueeze(2)
                self.assertTrue(torch.equal(actual, expected))
                self.assertTrue(torch.equal(actual[:1], self.noise[:1]))

    def test_single_frame_pair_is_antithetic(self):
        noise = couple_noise(self.noise[:2])
        self.assertTrue(torch.equal(noise[0], -noise[1]))

    def test_multiple_frames_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "expects image latents"):
            couple_noise(self.noise.repeat(1, 1, 2, 1, 1))
