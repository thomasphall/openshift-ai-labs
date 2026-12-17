# Measure inference latency

Compare time to first token by cache mode and replica placement using a local CSV of request timings.

## What this proves

That inference latency comparisons can be made repeatable: `latency.py` groups time-to-first-token samples by cache mode and replica placement and reports the sample count, median and nearest-rank p95 for each group from a local CSV.

```mermaid
flowchart TD
  A[Cold requests] --> C[Group by placement]
  B[Warm requests] --> C
  C --> D[Median and p95]
```

## Run the example

Use Python 3.9+. The sample is synthetic. Replace it with timings in milliseconds from the same model, token counts and concurrency. Track failed requests separately. Collect enough samples for a meaningful tail estimate. This report uses nearest-rank p95.

```sh
python3 latency.py sample.csv
```

![Example run](example.png)

[Field guide](https://thomasphall.github.io/posts/openshift-shared-kv-cache-benchmark/) · [Thomas Hall](https://github.com/thomasphall)

Personal project. Linked articles and excerpts by Thomas Hall are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## License

Code in this repository is licensed under the [Apache License 2.0](LICENSE).
