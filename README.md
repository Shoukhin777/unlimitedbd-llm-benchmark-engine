# UnlimitedBD LLM Benchmark Engine

Created and owned by Shoukhin.

Measure actual bounded Ollama generation requests and summarize reported prompt processing and generation throughput separately.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the synthetic benchmark first. Actual generation requires explicit python tool.py example.json --origin APPROVED_OLLAMA_ROOT and uses the selected model sequentially. It may load a model and consume resources. Do not run on a busy production backend without permission.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Explicit model, short prompt, repeat count and maximum generated tokens; fixture responses or approved Ollama origin.

Output: Per-run reported token counts, generation and prompt tokens/second and median metrics.

Limitations: Actual execution may consume GPU/CPU resources and load a model; it is opt-in and not performed against production in testing. No model pulls, model management, hardware ranking or uncontrolled concurrency. Metrics are server-reported.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Ollama #LlmBenchmark #Inference #TokensPerSecond #Performance #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
