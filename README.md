# Arithmetic Tensor Geometry

## Production Prompt

Create an extraordinary English-language YouTube documentary about Arithmetic Tensor Geometry (ATG). Tell the remarkable story of how recent mathematical research connects seemingly unrelated problems such as matrix multiplication, Schanuel’s conjecture, π and e through Euclidean and arithmetic tensor geometry. Reveal how these discoveries are connected, why they matter and what they make possible. Explain with Richard Feynman’s clarity and simplicity, providing the minimum sufficient context for intellectually curious nonspecialists. Explain unfamiliar terminology and notation naturally as they become relevant. Make the film so fascinating, insightful and memorable that six months later viewers can still explain these connections to a friend.

Research extensively, pursue original insights and uphold uncompromising scientific rigor. Before choosing a creative direction, watch and analyze all 11 Quanta and 3Blue1Brown reference films in README.md in full with sound. Launch parallel creative subagents to explore radically different approaches. Exercise complete creative and intellectual freedom. Aspire to surpass the references.

Launch independent subagents to watch and critically evaluate intermediate cuts and the finished film with sound, each evaluating one dimension. Verify factual claims against original sources. Independently scrutinize the logic and validity of all mathematical reasoning and original deductions. Clearly distinguish established results, unverified claims and speculation. Evaluate explanatory clarity, storytelling, visual reasoning and cinematic quality against the strongest examples of each dimension among the 11 Quanta and 3Blue1Brown reference films. Relentlessly improve, render, review and iterate until the film passes independent evaluation across every dimension.

> **Private production** · Preserve all production artifacts, intermediate cuts and finished films in the configured private [Google Cloud Storage bucket](https://console.cloud.google.com/storage/browser/gen-lang-client-0687362599-atg-documentary?project=gen-lang-client-0687362599) using [versioned checkpoints](#private-checkpoints). Verify storage access before production and preserve recoverable progress throughout. Keep credentials and production materials private. Leave publication to the owner and obtain approval before incurring expenses.

## Reference Films

### Quanta Magazine

- [The Biggest Project in Modern Mathematics](https://www.youtube.com/watch?v=_bJeKUosqoY)
- [The Riemann Hypothesis, Explained](https://www.youtube.com/watch?v=zlm1aajH6gY)
- [The Year Mathematics Changed Forever](https://www.youtube.com/watch?v=PFJg8_-cTds)
- [A Once-in-a-Century Proof: The Kakeya Conjecture](https://www.youtube.com/watch?v=5J3tYU_-IZI)
- [How AI Discovered a Faster Matrix Multiplication Algorithm](https://www.youtube.com/watch?v=fDAPJ7rvcUw)

### 3Blue1Brown

- [But what is the Riemann hypothesis?](https://www.youtube.com/watch?v=sD0NjbwqlYw)
- [Why do prime numbers make these spirals?](https://www.youtube.com/watch?v=EK32jo7i5LQ)
- [But what are Hamming codes? The origin of error correction](https://www.youtube.com/watch?v=X8jsijhllIA)
- [But what is a neural network?](https://www.youtube.com/watch?v=aircAruvnKk)
- [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M)
- [But how does bitcoin actually work?](https://www.youtube.com/watch?v=bBC-nXj3Ng4)

## Research Foundation

[RESEARCH.md](RESEARCH.md) is an optional research resource. Independently verify, challenge and extend its contents. Its scope, organization and examples carry no creative or editorial authority.

## Private checkpoints

Keep all production artifacts under the ignored `work/` directory, including scripts, source assets, prompts, project files, every render, review notes, final masters and handoff materials. Keep credentials outside it. Save after each milestone and completed render, before replacing files and before ending a session. Pause writes while saving. If storage fails, preserve local work and report the failed checkpoint.

<details>
<summary>Save, verify and resume</summary>

From the checkout root, use Python 3.9+, the cloud environment’s keyless `gcloud` connection and its private `ATG_GCS_BUCKET` setting. Run `list` on a new session. Resume existing local work if present. On a fresh checkout, restore the last verified version. The numbers below are examples. A setup-only `probe` command tests two tiny synthetic revisions under `checks/` without touching production history.

```sh
python3 .tools/atg_gcs.py list
python3 .tools/atg_gcs.py plan
python3 .tools/atg_gcs.py save --label "First rough cut"
python3 .tools/atg_gcs.py verify v000001
```

Each save reuses identical content and commits a new numbered manifest last. The manifest in `atg/versions/` records the Git revision, paths, checksums and exact Cloud Storage generations. Videos live in `atg/renders/` and other files in `atg/objects/`. `list` shows private video locations. `verify` downloads and checks the saved bytes. Verify the final handoff and report its version privately.

To recover into an empty checkout, run `python3 .tools/atg_gcs.py restore v000001`. Restore verifies all files before exposing `work/` and refuses to overwrite an existing directory. Resume from the handoff notes in that version.

</details>
