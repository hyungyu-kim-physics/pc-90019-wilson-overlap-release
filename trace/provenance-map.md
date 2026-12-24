# Evidence map

The five streams under original/ contain documentary extracts. Object keys and original time strings are retained where present. The wrapper records use UTC. No clock synchronization between workers is assumed.

| Stream | Source and interpretation |
|---|---|
| [initial](original/initial.jsonl) | First research run. 48 of 110 records. Join request and result by key. The original seq counts gaps. The selection includes seq 46 and its result, related searches and target heading, then seq 87–110. Time is the wrapper clock. |
| [search](original/search.jsonl) | 20 of 25 research lookups, ordered by t. Each key has a request a, operation n and end. response_excerpt is a projection of returned source metadata or URLs. Opaque handles were masked. Full web bodies are not included. |
| [revision](original/revision.jsonl) | Main development stream, 25 of 48 calls. Keys s0–s38 were in the first log and s39–s47 in a continuation. Read a.cmd and r.output together. The clock pair t and end marks dispatch and wrapper return. The scalar comparison s42 is in sequence here. |
| [corner](original/corner.jsonl) | Four objects in source array order. A leading clock in r.output is the shell sample. |
| [young](original/young.jsonl) | Source rows 1, 3–6 and 8–11. A leading clock in output is the shell sample. The status field describes the shell, not convergence of an optimizer. |
| [topology](experiments/topology-summary.md) | Summary with sampled shell times. Compare [the trial](experiments/topo_test.py.txt), [symbolic search](experiments/topo_sym.py.txt), [top2](experiments/top2.py.txt), [top3](experiments/top3.py.txt), [the earlier collective program](experiments/collective.py.txt) and [the orientation argument](experiments/topology.md). These are artifacts, not additional timestamped calls. |

[Exploration](experiments/explore.py.txt), [an unfinished determinant route](experiments/derive.py.txt) and [the optimizer](experiments/young_opt.py.txt) preserve intermediate source. The [ordered](experiments/young-output.txt) and [averaged](experiments/symm-output.txt) checks are also available. The [collective output](experiments/collective.out) predates the extension to two more caps in s9. The .py.txt suffix keeps historical files separate from the current test suite.

The stream files use normalized JSON spacing. The added selection field describes a cut. Earlier redactions can also occur inline. Clock samples are preserved even when payloads are shortened. In total, 82 calls have some recorded return, including 32 source metadata extracts and five deferred shell returns. This describes the selection only. [Limitations](limitations.md) lists missing material.

## RC2 between RC1 and RC3

The supplied addendum retains the RC1 conventions and its checker uses the RC1 vector. The original files were supplied after RC3. Their technical content agrees with the earlier handoff. The date in the supplement is 24 December 2026. No session timestamp, optimizer transcript, exact generation time or sequence of tool calls came with it. There is no new JSONL stream.

[Mathematical sections](experiments/rc2/mathematical-extract.md) are excerpted from the addendum. The [public checker](experiments/rc2/rc2_certificate.py) retains the arithmetic and the 45 integers. It makes the determinant guard unconditional and scopes the weight iterator to each call. Its stdout matched [the later run of the supplied original](verification/rc2-replay.txt). Neither file is a transcript. The cited historical failed lookups are left intact. The supplied diagnostic in checks/ is a separate item.
