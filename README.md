# Voice Lab for Kaggle

Generate narration from a reference recording and a script in a password-protected Gradio interface. Voice Lab runs Qwen3-TTS 1.7B Base or Chatterbox Multilingual V3 on one or two T4 GPUs. Use only recordings you own or have permission to use for voice cloning.

## Choose an engine

| | Qwen3-TTS | Chatterbox Multilingual V3 |
|---|---|---|
| Reference recording | Required | Required |
| Exact transcript of the recording | Required | Optional field, ignored by this engine |
| English narration | Yes | Yes |
| Hindi narration | Unavailable in this notebook | Yes |
| Delivery controls | Record the reference in the style you want | Adjust exaggeration and CFG weight |

The **Narration language** menu changes when you switch engines. Check the selection before generating. Both engines accept a recording from your microphone or an uploaded WAV.

## First run

1. Download [the notebook](Voice_Lab_Dual_T4.ipynb) and import it into a **private** Kaggle notebook. Enable Internet and select a T4 GPU or T4 ×2.
2. Add a Kaggle secret named `VOICE_LAB_PASSWORD` and grant the notebook access, or use the hidden prompt in the last cell. Choose a unique password of at least 12 characters.
3. Run the five code cells in order. Setup downloads dependencies into separate environments. If one engine fails its checks, the other can still run.
4. Open the Gradio share link in a separate tab. Sign in as `studio` with your password. Keep the session running.
5. Upload a short, clean WAV. For Qwen, enter the exact words spoken in the recording. For Hindi narration, choose Chatterbox and select Hindi.
6. Enter your script, select **Generate narration**, then download the WAV. The first run downloads model weights.

## Make your first voiceover

For an English test with Qwen, record yourself saying *I took the early train to Dumka.* Copy those exact words into **Exact reference transcript**. In **Script**, enter the new words you want to hear.

```text
At sunrise, the platform was almost empty.
Then I heard a familiar voice behind me.
```

Start with the default pause of 0.30 seconds. Listen to the break after “empty.” If the second line comes in too quickly, increase the pause to 0.50 seconds and generate again. The slider adds silence on top of any pause the model produces.

For Hindi, switch to Chatterbox, choose **Hindi** and try this script with a recording you have permission to use.

```text
सुबह स्टेशन पर गिने-चुने लोग थे।
तभी पीछे से किसी ने मेरा नाम पुकारा।
```

### Control the pacing

- Start a new line wherever you want a section break. Extra blank lines are ignored.
- The default limit is 450 characters per section. Longer lines split automatically. The splitter looks for punctuation first, then whitespace, and cuts at the limit if necessary.
- For a longer pause at just one point, generate the two passages separately and set the gap in your editor. The notebook applies the same silence setting to every section boundary.

## Test both GPUs

Enable **Parallel sections** and try these two lines together.

```text
The first train left before sunrise.
By noon, the platform was empty.
```

Each line creates a separate section. Workers take the next available section and the notebook joins the results in script order. Each GPU loads its own model copy. A single section uses one GPU. Compare warm runs with parallel processing enabled and disabled. Check the section counts in the results before drawing conclusions about speed.

### Read the generation report

A result of **30 seconds of audio in 15 seconds** means **2× real time**. This example illustrates the calculation. Your speed depends on the engine, script and session.

- **Model loaded** means the worker had to load the model. **Model reused** means it was already in memory.
- **Voice prepared** means the worker processed the reference. **Voice reused** means it could use its cached prompt. Each GPU keeps its own cache.
- **GiB allocated** reports memory allocated by PyTorch on that worker. Use **Refresh GPU usage** to check overall GPU activity.

## Continue in a new Kaggle session

1. Click **Create backup**, then save the ZIP from **Download backup**. Download the finished WAV separately.
2. Start the new session and run the five cells again. Open the new Gradio link and sign in.
3. Choose your ZIP under **Upload backup to restore**. Uploading it replaces the active project, so save any current work first.
4. Check the engine and language. Set **Parallel sections** and **Force eager attention** again if needed. These controls are outside the backup.

## Troubleshooting

- **Only one GPU is working** — check that Kaggle assigned two GPUs, enable Parallel sections and use at least two nonempty lines. A short section may finish before you refresh the monitor, so check the final section counts.
- **Hindi is missing** — select Chatterbox. If it is absent from the engine menu, check the installation log in the first cell.
- **No GPU detected** — enable a GPU and restart the Kaggle session.
- **Missing engine** — inspect the first cell's installation log. Chatterbox and Perth currently install from their moving master branches, so installs may change over time.
- **Qwen fails** — try Force eager attention. Unload models to reset the cached workers.
- **Lost project after restart** — autosave is temporary. Export the project ZIP before stopping the session and import it on the next run. Download generated WAVs separately.

## Privacy

The Gradio share link is reachable over the internet. Everyone with the link and password shares one project. Keep both private and stop the session when finished. Only import your own trusted backups.

The ZIP can contain your reference voice, transcript, script and settings. **Clear project** removes the active project, reference and current server backup and unloads workers. It leaves generated WAVs in `/kaggle/working/voice_lab/outputs`, downloaded files and possible temporary uploads. Check Kaggle outputs before saving a version or sharing anything.

## Development

Run `python -m unittest discover -s tests -v` with Python 3.10+ from the repository root. These checks use the standard library and do not install models. See [contribution notes](CONTRIBUTING.md) for GPU checks.

Shiv Murmu adapted and reviewed AI-assisted code for Kaggle.

## License

Voice Lab's original code and documentation are available under the [MIT License](LICENSE). Third-party libraries and model weights remain subject to their own licenses. This license grants no rights to anyone’s voice or recordings.
