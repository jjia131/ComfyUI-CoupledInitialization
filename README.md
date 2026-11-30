<div align="center">

<img src="assets/banner-intro.gif" alt="Ink spreads into two noise tiles and reveals two whale illustrations" width="100%">

**Authors** · [Jing Jia](https://jjia131.github.io/) · [Guanyang Wang](https://guanyangwang.github.io/)

[![License](https://img.shields.io/badge/license-MIT-4e6868?style=flat-square&labelColor=3e4f4d)](LICENSE)
[![Dependencies](https://img.shields.io/badge/dependencies-none-4e6868?style=flat-square&labelColor=3e4f4d)](pyproject.toml)
[![arXiv](https://img.shields.io/badge/arXiv-2605.11311-875640?style=flat-square&labelColor=3e4f4d)](https://arxiv.org/abs/2605.11311)
[![ICLR 2026](https://img.shields.io/badge/ICLR-2026-875640?style=flat-square&labelColor=3e4f4d)](https://proceedings.iclr.cc/paper_files/paper/2026/file/20b6b87ca17792337f414d948af7b0e8-Paper-Conference.pdf)

[Install](#install) · [Use it](#use-it) · [Workflows](#example-workflows) · [How it works](#how-it-works) · [Papers](#paper--citation) · [中文](README.zh-CN.md)

</div>

---

**Coupled Initialization** helps generate more diverse images in a batch with the same number of denoising steps.
It requires no training or extra dependencies.

**Tested models** include Anima Base v1.0, FLUX.1-schnell, FLUX.3 Image Klein Distilled,
Krea 2 Turbo, MiniMax H3 Image, MOSS-Image SFT, Qwen-Image 2.1, SD1.5, SDXL, and Z-Image-Turbo.

The [example workflows](#example-workflows) compare independent and coupled noise with the
same prompt, seed and sampling settings.

### Independent noise vs. Coupled Initialization

**Anima Base v1.0** · 768×768 · K = 2 · CFG 4 · euler/simple · 30 steps · strength 1

*Anime fantasy illustration of a person in a yellow raincoat watching a giant blue whale swimming through sunset clouds above a hillside town.*

<table align="center">
  <thead>
    <tr>
      <th align="center">Independent Initialization</th>
      <th align="center">Coupled Initialization</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><img src="assets/examples/comparison-reference.jpg" alt="Shared first image" width="205"></td>
      <td align="center"><img src="assets/examples/comparison-reference.jpg" alt="Shared first image" width="205"></td>
    </tr>
    <tr>
      <td align="center"><img src="assets/examples/comparison-independent.jpg" alt="Independent second image" width="205"></td>
      <td align="center"><img src="assets/examples/comparison-coupled.jpg" alt="Coupled second image" width="205"></td>
    </tr>
  </tbody>
</table>

The first image is pixel-identical in both branches. [Workflow](examples/anima_comparison.json)

SSCD distance increases from **0.731** to **0.797**. Mean CLIPScore changes from **0.907** to **0.920**.

## Install

Use **v0.2.0** or later to run the full set of example workflows. Extract the install ZIP into
`ComfyUI/custom_nodes` or link a local checkout there.

```bash
ln -s /path/to/ComfyUI-CoupledInitialization ComfyUI/custom_nodes/ComfyUI-CoupledInitialization
```

Restart ComfyUI. To find the published version, search for **Coupled Initialization** in ComfyUI Manager.

## Use it

Add **Coupled Initialization** (`sampling → custom_sampling → noise`), connect its **noise** output
to **SamplerCustomAdvanced → noise** in place of `RandomNoise`, and set the empty latent's
**batch_size** to K.

| Input | Range | Default | What it does |
| --- | --- | --- | --- |
| `seed` | 0 to 2⁶⁴−1 | `0` | Seed for the whole batch. Keep it fixed when comparing against IID. |
| `strength` | 0.0 to 1.0 | `1.0` | `0` reproduces native IID noise exactly; `1` is maximum repulsion. |
| **K** | ≥ 1 | From latent | K is the latent's `batch_size`. Start with 2 or 3; K = 1 uses native noise. |

At **K = 2, strength = 1** the pair is exactly `(ε, −ε)`, the
antithetic noise of our ICLR 2026 paper,
[Antithetic Noise in Diffusion Models](https://arxiv.org/abs/2506.06185).

## Example workflows

These workflows use the same prompt, seed and sampling settings in each branch. Start at K = 2.
For a larger gallery, increase `batch_size` on the empty latent. Install a ComfyUI version
with native support for the model and select your local weights in the loader nodes.

| Model | Workflow | Model files |
| --- | --- | --- |
| **Anima Base v1.0** | [Comparison](examples/anima_comparison.json) | [CircleStone Labs weights](https://huggingface.co/circlestone-labs/Anima) |
| **FLUX.1-schnell** | [K = 2](examples/flux_schnell_k2_comparison.json) · [K = 3](examples/flux_schnell_k3_comparison.json) | [Diffusion model and VAE](https://huggingface.co/black-forest-labs/FLUX.1-schnell/tree/main) · [Text encoders](https://huggingface.co/comfyanonymous/flux_text_encoders/tree/main) |
| **FLUX.3 Image Klein Distilled** | [Comparison](examples/flux3_klein_distilled_comparison.json) | [Black Forest Labs weights](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy) |
| **Krea 2 Turbo** | [Comparison](examples/krea2_turbo_comparison.json) | [Comfy-Org weights](https://huggingface.co/Comfy-Org/Krea-2) |
| **MiniMax H3 Image** | [Comparison](examples/minimax_h3_image_comparison.json) | [Image weights](https://huggingface.co/Comfy-Org/MiniMax-H3-Image) · [Text encoder](https://huggingface.co/Comfy-Org/MiniMax-H3) |
| **MOSS-Image SFT** | [Comparison](examples/moss_image_comparison.json) | [Comfy-Org weights](https://huggingface.co/Comfy-Org/MOSS-Image) |
| **Qwen-Image 2.1** | [Comparison](examples/qwen_image_2_1_comparison.json) | [Comfy-Org weights](https://huggingface.co/Comfy-Org/Qwen-Image-2.1) |
| **SD1.5** | [K = 2](examples/sd15_k2_comparison.json) | [FP16 checkpoint](https://huggingface.co/Comfy-Org/stable-diffusion-1.5/blob/main/v1-5-pruned-emaonly-fp16.safetensors) |
| **SDXL** | [K = 2](examples/sdxl_k2_comparison.json) · [K = 3](examples/sdxl_k3_comparison.json) | [Base checkpoint](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/sd_xl_base_1.0.safetensors) |
| **Z-Image-Turbo** | [Comparison](examples/z_image_turbo_comparison.json) | [Comfy-Org weights](https://huggingface.co/Comfy-Org/Z-Image-Turbo) |

- **MOSS-Image** compares independent noise, initial coupling, and initial plus step coupling.
  In the third branch, **Coupled Initialization** couples the starting batch and
  **Coupled ER-SDE Sampler** couples every fresh noise draw inside the native ER-SDE loop.
  Both nodes use the same strength, and the first image keeps its native noise at each draw.
- **MiniMax H3 Image** uses **Serial Euler Sampler**, which draws the full noise batch and
  denoises one image at a time. Set the gallery size with **Repeat Latent Batch → amount**.
- **FLUX.1-schnell** and **FLUX.3** require Hugging Face access to their model repositories.

## How it works

In a batch of two, ComfyUI normally draws a separate noise pattern for each image, `ε` and `η`.
At full coupling strength, the first image keeps `ε` and the second starts from `−ε`, with every value flipped in sign.
Starting farther apart can make the outputs more distinct with the same prompt, model and sampler.

![Independent noise uses ε and η. Coupled noise uses ε and its inverse −ε.](assets/coupling-diagram.svg)

<details>
<summary>Formula and compatible latents</summary>

- For a batch of K ≥ 2, any two starting noises have Gaussian correlation `ρ = −strength / (K − 1)`.
- `strength = 0` falls back to native independent noise. `strength = 1` gives the most negative correlation, so with K = 2 the pair is exactly ε and −ε.
- K = 1 always uses native behavior. Every starting noise, including −ε, is still a standard Gaussian on its own.
- The initialization node outputs ComfyUI `NOISE` for `SamplerCustomAdvanced` or another compatible consumer.
- Image latents may be `[B,C,H,W]` or `[B,C,1,H,W]`. Coupling needs distinct `batch_index` values, and fresh empty latents are the simplest way to get them.
- For half-precision noise, reductions use float32 and the output keeps its input dtype. Float64 stays in float64.
- Deterministic samplers only need the coupled start. ER-SDE adds fresh noise at several steps, and the optional `Coupled ER-SDE Sampler` can couple those draws too in supported workflows.

</details>

## Paper & citation

Coupled Initialization builds on two papers:

* [Couple to Control: Joint Initial Noise Design in Diffusion Models](https://arxiv.org/abs/2605.11311).
  [Jing Jia](https://jjia131.github.io/), [Liyue Shen](https://liyueshen.engin.umich.edu/) and [Guanyang Wang](https://guanyangwang.github.io/). arXiv, 2026.
* [Antithetic Noise in Diffusion Models](https://arxiv.org/abs/2506.06185).
  [Jing Jia](https://jjia131.github.io/), [Sifan Liu](https://liusf15.github.io/), [Bowen Song](https://efzero.github.io/), [Wei Yuan](https://statistics.rutgers.edu/people-pages/graduate-students/graduate-student-detail/167-fourth-year/624-wei-yuan), [Liyue Shen](https://liyueshen.engin.umich.edu/) and [Guanyang Wang](https://guanyangwang.github.io/). ICLR 2026.

Please cite both papers if you use Coupled Initialization in research.

### BibTeX

```bibtex
@misc{jia2026couplecontrol,
  title={Couple to Control: Joint Initial Noise Design in Diffusion Models},
  author={Jing Jia and Liyue Shen and Guanyang Wang},
  year={2026},
  eprint={2605.11311},
  archivePrefix={arXiv},
  primaryClass={cs.LG},
  url={https://arxiv.org/abs/2605.11311}
}

@inproceedings{jia2026antithetic,
  title={Antithetic Noise in Diffusion Models},
  author={Jing Jia and Sifan Liu and Bowen Song and Wei Yuan and Liyue Shen and Guanyang Wang},
  booktitle={International Conference on Learning Representations},
  year={2026},
  url={https://proceedings.iclr.cc/paper_files/paper/2026/file/20b6b87ca17792337f414d948af7b0e8-Paper-Conference.pdf}
}
```

<div align="center">

[MIT license](LICENSE) · [Citation metadata](CITATION.cff) · [中文说明](README.zh-CN.md)

</div>
