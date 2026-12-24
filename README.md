# Voice Lab for Kaggle

Generate narration from a reference recording and a script in a password-protected Gradio interface. Voice Lab runs Qwen3-TTS 1.7B Base or Chatterbox Multilingual V3 on one or two T4 GPUs. Use only recordings you own or have permission to use for voice cloning.

## First run

1. Download [the notebook](Voice_Lab_Dual_T4.ipynb) and import it into a **private** Kaggle notebook. Enable Internet and select a T4 GPU or T4 ×2.
2. Add a Kaggle secret named `VOICE_LAB_PASSWORD` and grant the notebook access, or use the hidden prompt in the last cell. Choose a unique password of at least 12 characters.
3. Run the five code cells in order. Setup downloads dependencies into separate environments. If one engine fails its checks, the other can still run.
4. Open the Gradio share link in a separate tab. Sign in as `studio` with your password. Keep the session running.
5. Upload a short, clean WAV. For Qwen, enter the exact words spoken in the recording. For Hindi narration, choose Chatterbox and select Hindi.
6. Enter your script, select **Generate narration**, then download the WAV. The first run downloads model weights.

## Test both GPUs

Enable **Parallel sections** and try these two lines together.

```text
The first train left before sunrise.
By noon, the platform was empty.
```

Each line creates a separate section. Workers take the next available section and the notebook joins the results in script order. Each GPU loads its own model copy. A single section uses one GPU. Compare warm runs with parallel processing enabled and disabled. Check the section counts in the results before drawing conclusions about speed.

## Troubleshooting

- **No GPU detected** — enable a GPU and restart the Kaggle session.
- **Missing engine** — inspect the first cell's installation log. Chatterbox and Perth currently install from their moving master branches, so installs may change over time.
- **Qwen fails** — try Force eager attention. Unload models to reset the cached workers.
- **Lost project after restart** — autosave is temporary. Export the project ZIP before stopping the session and import it on the next run. Download generated WAVs separately.

## Privacy

The Gradio share link is reachable over the internet. Everyone with the link and password shares one project. Keep both private and stop the session when finished. Only import your own trusted backups.

The ZIP can contain your reference voice, transcript, script and settings. **Clear project** removes the active project, reference and current server backup and unloads workers. It leaves generated WAVs in `/kaggle/working/voice_lab/outputs`, downloaded files and possible temporary uploads. Check Kaggle outputs before saving a version or sharing anything.

## Development

Run `python -m unittest discover -s tests -v` with Python 3.10+ from the repository root. These checks use the standard library and do not install models. See [contribution notes](CONTRIBUTING.md) for GPU checks.

Shiv Murmu adapted and reviewed AI-assisted code for Kaggle. The notebook downloads third-party software and models. Their respective terms apply. No project license has been selected yet.
