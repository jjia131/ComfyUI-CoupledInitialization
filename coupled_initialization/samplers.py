"""Samplers for coupled noise and serial image generation."""

import torch

from .noise import couple_noise, validate_image_batch


def sample_coupled_er_sde(model, x, sigmas, extra_args=None, callback=None, disable=None, *, strength):
    from comfy.k_diffusion.sampling import default_noise_sampler, sample_er_sde

    noise_sampler = None
    if strength > 0 and x.shape[0] > 1:
        native_draw = default_noise_sampler(x, seed=(extra_args or {}).get("seed"))

        def noise_sampler(sigma, sigma_next):
            return couple_noise(native_draw(sigma, sigma_next), strength)

    return sample_er_sde(
        model, x, sigmas, extra_args=extra_args, callback=callback,
        disable=disable, noise_sampler=noise_sampler,
    )


def sample_euler_serial(noise, guider, sigmas, latent_image):
    import latent_preview
    from comfy import model_management, sample, samplers, utils
    from nodes import LatentFromBatch

    latent = latent_image.copy()
    samples = sample.fix_empty_latent_channels(
        guider.model_patcher, latent["samples"],
        latent.get("downscale_ratio_spacial"), latent.get("downscale_ratio_temporal"),
    )
    validate_image_batch(samples)
    latent["samples"] = samples
    batch_noise = noise.generate_noise(latent)
    sampler = samplers.sampler_object("euler")
    latent_from_batch = LatentFromBatch()
    output_device = model_management.intermediate_device()
    outputs = []
    for index in range(samples.shape[0]):
        single, = latent_from_batch.frombatch(latent, index, 1)
        callback = latent_preview.prepare_callback(guider.model_patcher, sigmas.shape[-1] - 1)
        rendered = guider.sample(
            batch_noise[index:index + 1], single["samples"], sampler, sigmas,
            denoise_mask=single.get("noise_mask"), callback=callback,
            disable_pbar=not utils.PROGRESS_BAR_ENABLED, seed=noise.seed,
        )
        outputs.append(rendered.to(output_device))

    latent.pop("downscale_ratio_spacial", None)
    latent.pop("downscale_ratio_temporal", None)
    latent["samples"] = torch.cat(outputs, dim=0)
    return latent
