# Release checklist

## Verify the release

- Check that `pyproject.toml`, `coupled_initialization/__init__.py` and `CITATION.cff`
  agree on the version. This release is **v0.2.0**.
- Install the checkout or install ZIP in `ComfyUI/custom_nodes` and restart ComfyUI.
  Confirm that **Coupled Initialization**, **Coupled ER-SDE Sampler** and **Serial Euler Sampler** appear.
- Open the Anima comparison and the MOSS-Image workflow with their local weights.
  Confirm that the MOSS-Image workflow has three branches and the third uses both coupling nodes.
- Review both READMEs for the animated banner, author links, comparison gallery and two visible BibTeX
  entries. The examples table should link to all 12 workflows.

## Publish the update

- Store a Comfy Registry API key for publisher `jjia-momo` as the GitHub Actions repository secret
  `REGISTRY_ACCESS_TOKEN`.
- Commit and push the changes to `main` in the
  [existing GitHub repository](https://github.com/jjia131/ComfyUI-CoupledInitialization).
  A push that changes `pyproject.toml` starts the **Publish to Comfy Registry** workflow for
  `coupledInitialization`. Publish is skipped when the secret is missing.
- If the secret was added after the push, open **Actions → Publish to Comfy Registry → Run workflow**
  and select `main`.
- Create a GitHub release for the `v0.2.0` tag and attach the install ZIP.
- Confirm that the [Registry entry](https://registry.comfy.org/nodes/coupledInitialization)
  and ComfyUI Manager offer **0.2.0**.

For a manual Registry release from a committed checkout, use Comfy CLI.

```bash
pip install comfy-cli
comfy node publish
```

The Registry packages Git-tracked files. See the [official publishing guide](https://docs.comfy.org/registry/publishing).
