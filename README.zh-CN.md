<div align="center">

<img src="assets/banner-intro.gif" alt="墨滴分成两格噪声，逐渐显出两张云中鲸鱼插画" width="100%">

**作者** · [Jing Jia](https://jjia131.github.io/) · [Guanyang Wang](https://guanyangwang.github.io/)

[![License](https://img.shields.io/badge/license-MIT-4e6868?style=flat-square&labelColor=3e4f4d)](LICENSE)
[![Dependencies](https://img.shields.io/badge/dependencies-none-4e6868?style=flat-square&labelColor=3e4f4d)](pyproject.toml)
[![arXiv](https://img.shields.io/badge/arXiv-2605.11311-875640?style=flat-square&labelColor=3e4f4d)](https://arxiv.org/abs/2605.11311)
[![ICLR 2026](https://img.shields.io/badge/ICLR-2026-875640?style=flat-square&labelColor=3e4f4d)](https://proceedings.iclr.cc/paper_files/paper/2026/file/20b6b87ca17792337f414d948af7b0e8-Paper-Conference.pdf)

[安装](#安装) · [使用](#使用) · [工作流](#示例工作流) · [原理](#原理) · [论文](#论文与引用) · [English](README.md)

</div>

---

**Coupled Initialization** 用相同的去噪步数生成更多样的图像，无需训练或额外依赖。

**已验证支持的模型**包括 Anima Base v1.0、FLUX.1-schnell、FLUX.3 Image Klein Distilled、
Krea 2 Turbo、MiniMax H3 Image、MOSS-Image SFT、Qwen-Image 2.1、SD1.5、SDXL 和 Z-Image-Turbo。

[示例工作流](#示例工作流)在相同的 prompt、seed 和采样设置下，对比原生 IID 噪声与耦合噪声。

### 独立噪声与耦合噪声对比

**Anima Base v1.0** · 768×768 · K = 2 · CFG 4 · euler/simple · 30 步 · strength 1

*Anime fantasy illustration of a person in a yellow raincoat watching a giant blue whale swimming through sunset clouds above a hillside town.*

<table align="center">
  <thead>
    <tr>
      <th align="center">独立初始化</th>
      <th align="center">耦合初始化</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><img src="assets/examples/comparison-reference.jpg" alt="共同的第一张图" width="205"></td>
      <td align="center"><img src="assets/examples/comparison-reference.jpg" alt="共同的第一张图" width="205"></td>
    </tr>
    <tr>
      <td align="center"><img src="assets/examples/comparison-independent.jpg" alt="独立噪声的第二张图" width="205"></td>
      <td align="center"><img src="assets/examples/comparison-coupled.jpg" alt="耦合噪声的第二张图" width="205"></td>
    </tr>
  </tbody>
</table>

两条分支的第一张图逐像素相同。[复现工作流](examples/anima_comparison.json)

本例中，两张图之间的 SSCD 距离为 **0.731 → 0.797**，平均 CLIPScore 为 **0.907 → 0.920**。

## 安装

如需运行全部示例工作流，请使用 **v0.2.0** 或更高版本。把安装 ZIP 解压到 `ComfyUI/custom_nodes`，
也可以把本地仓库链接到该目录。

```bash
ln -s /path/to/ComfyUI-CoupledInitialization ComfyUI/custom_nodes/ComfyUI-CoupledInitialization
```

之后重启 ComfyUI。可以在 ComfyUI Manager 中搜索 **Coupled Initialization** 查看已发布版本。

## 使用

添加 **Coupled Initialization** 节点（菜单路径 `sampling → custom_sampling → noise`），把它的
**noise** 输出接到 **SamplerCustomAdvanced → noise**，替换掉原来的 `RandomNoise`，再把
empty latent 的 **batch_size** 设为 K。

| 输入 | 取值范围 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `seed` | 0 至 2⁶⁴−1 | `0` | 整组图片的种子。与 IID 对比时保持固定。 |
| `strength` | 0.0 至 1.0 | `1.0` | `0` 完全复现原生 IID 噪声；`1` 为最大排斥。 |
| **K** | ≥ 1 | 由 latent 决定 | K 来自 latent 的 `batch_size`。建议先试 2 或 3；K = 1 使用原生噪声。 |

batch 中的第一份噪声保持不变，可作为原生噪声的对照参考。
当 **K = 2 且 strength = 1** 时，这一对正好是 `(ε, −ε)`，即我们 ICLR 2026 论文
[Antithetic Noise in Diffusion Models](https://arxiv.org/abs/2506.06185) 研究的 antithetic noise。

## 示例工作流

各对照分支共用 prompt、seed 和采样设置，默认生成两张。需要更多图片时，调大 empty latent 的
`batch_size`。请选择原生支持相应模型的 ComfyUI 版本，并在加载节点中选好本地权重。

| 模型 | 工作流 | 模型文件 |
| --- | --- | --- |
| **Anima Base v1.0** | [对照工作流](examples/anima_comparison.json) | [CircleStone Labs 权重](https://huggingface.co/circlestone-labs/Anima) |
| **FLUX.1-schnell** | [K = 2](examples/flux_schnell_k2_comparison.json) · [K = 3](examples/flux_schnell_k3_comparison.json) | [扩散模型与 VAE](https://huggingface.co/black-forest-labs/FLUX.1-schnell/tree/main) · [文本编码器](https://huggingface.co/comfyanonymous/flux_text_encoders/tree/main) |
| **FLUX.3 Image Klein Distilled** | [对照工作流](examples/flux3_klein_distilled_comparison.json) | [Black Forest Labs 权重](https://huggingface.co/black-forest-labs/flux-3-image-klein-comfy) |
| **Krea 2 Turbo** | [对照工作流](examples/krea2_turbo_comparison.json) | [Comfy-Org 权重](https://huggingface.co/Comfy-Org/Krea-2) |
| **MiniMax H3 Image** | [对照工作流](examples/minimax_h3_image_comparison.json) | [图像权重](https://huggingface.co/Comfy-Org/MiniMax-H3-Image) · [文本编码器](https://huggingface.co/Comfy-Org/MiniMax-H3) |
| **MOSS-Image SFT** | [对照工作流](examples/moss_image_comparison.json) | [Comfy-Org 权重](https://huggingface.co/Comfy-Org/MOSS-Image) |
| **Qwen-Image 2.1** | [对照工作流](examples/qwen_image_2_1_comparison.json) | [Comfy-Org 权重](https://huggingface.co/Comfy-Org/Qwen-Image-2.1) |
| **SD1.5** | [K = 2](examples/sd15_k2_comparison.json) | [FP16 权重](https://huggingface.co/Comfy-Org/stable-diffusion-1.5/blob/main/v1-5-pruned-emaonly-fp16.safetensors) |
| **SDXL** | [K = 2](examples/sdxl_k2_comparison.json) · [K = 3](examples/sdxl_k3_comparison.json) | [基础模型权重](https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/sd_xl_base_1.0.safetensors) |
| **Z-Image-Turbo** | [对照工作流](examples/z_image_turbo_comparison.json) | [Comfy-Org 权重](https://huggingface.co/Comfy-Org/Z-Image-Turbo) |

- **MOSS-Image** 比较全程独立、仅初始耦合、初始加逐步耦合。第三条分支用
  **Coupled Initialization** 耦合起始噪声，再用 **Coupled ER-SDE Sampler** 耦合
  原生 ER-SDE 循环每次新抽的噪声。两个节点用相同的 strength，第一张图每次都保留原生噪声。
- **MiniMax H3 Image** 用 **Serial Euler Sampler** 先抽整组噪声，再逐张去噪。用
  **Repeat Latent Batch → amount** 设置张数。
- **FLUX.1-schnell** 和 **FLUX.3** 都需要先在 Hugging Face 获取模型仓库的访问权限。

## 原理

一次生成两张图时，ComfyUI 通常分别抽取两份独立噪声 `ε` 和 `η`。
耦合强度设为 1 时，第一张仍用 `ε`，第二张用 `−ε`，也就是把第一份噪声里的每个数都取相反数。
两个起点相距更远，用同一个模型、提示词和采样器也有机会生成差别更明显的图。

![独立噪声组使用 ε 和 η。耦合噪声组使用 ε 和它的相反数 −ε。](assets/coupling-diagram.svg)

<details>
<summary>公式与兼容的 latent</summary>

- 批次大小 K ≥ 2 时，任意两份初始噪声的高斯相关系数为 `ρ = −strength / (K − 1)`。
- `strength = 0` 回到原生的独立噪声。`strength = 1` 给出最强的负相关，K = 2 时两份噪声正好是 ε 和 −ε。
- K = 1 时始终使用原生行为。每份初始噪声（包括 −ε）单独来看仍是标准高斯分布。
- 初始化节点输出 ComfyUI 的 `NOISE`，可接入 `SamplerCustomAdvanced` 或其他兼容的节点。
- 支持 `[B,C,H,W]` 和 `[B,C,1,H,W]` 形状的图像 latent。启用耦合时需要各不相同的 `batch_index`，直接使用新建的空 latent 最省事。
- 半精度噪声的归约在 float32 中计算，输出保留输入的数据类型。float64 保留双精度。
- 确定性采样器只需耦合初始噪声。ER-SDE 会在多个步骤加入新噪声，可选的 `Coupled ER-SDE Sampler` 能在支持的工作流中同样耦合这些新噪声。

</details>

## 论文与引用

本插件基于以下两篇论文，科研使用时请引用：

* **[Couple to Control: Joint Initial Noise Design in Diffusion Models](https://arxiv.org/abs/2605.11311)**
  [Jing Jia](https://jjia131.github.io/)、[Liyue Shen](https://liyueshen.engin.umich.edu/)、[Guanyang Wang](https://guanyangwang.github.io/)。arXiv，2026。
* **[Antithetic Noise in Diffusion Models](https://arxiv.org/abs/2506.06185)**
  [Jing Jia](https://jjia131.github.io/)、[Sifan Liu](https://liusf15.github.io/)、[Bowen Song](https://efzero.github.io/)、[Wei Yuan](https://statistics.rutgers.edu/people-pages/graduate-students/graduate-student-detail/167-fourth-year/624-wei-yuan)、[Liyue Shen](https://liyueshen.engin.umich.edu/)、[Guanyang Wang](https://guanyangwang.github.io/)。ICLR 2026。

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

[MIT 许可证](LICENSE) · [引用元数据](CITATION.cff) · [English](README.md)

</div>

