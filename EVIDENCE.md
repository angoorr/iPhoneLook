# Validation and build evidence

| Input | SHA-256 | Static graph inventory |
|---|---|---|
| KoO / Original | `977e47b50fd7b6457e2e68453d0713401703ec80099c95ba07005fd0c9fe1c73` | 36 nodes, 40 links |
| Baseline | `71b47a024a4e6a0c7b9cd270c8c05899bec1283b934ad75710871ee27cc3d79e` | 20 nodes, 16 links |

Both workflow files are extracted byte for byte from the user's ZIP. Static
validation checks graph routes, switch modes, model widgets, empty LoRA
selection and JPEG export settings. All six pinned public model sources
passed an exact nonzero HTTP byte-range probe. Provider metadata gave the
ten Civitai version/file IDs, names, sizes and SHA-256 values. Those ten
authenticated payloads remain to be verified on the Pod before publication.

The supplied graph calls RES4LYF for its KoO sampling route. The additionally
requested KoO Nodes Pack is pinned and installed. The new KJNodes pin was
selected from source that implements `SaveImageKJ` with JPEG format and
quality, as well as `VRAM_Debug`. All six upstream node archives were hashed
and unpacked by the same node installer used in the Dockerfile.

The Docker dependency check requires a single `cv2` provider and checks
a real dilation. It rejects the prior duplicate-OpenCV failure before
browser CI. SeedVR2 requires an available GPU device when defining its loader
schemas. CPU-only browser CI registers the saved CUDA selector with a
disposable schema fixture in its own image stage. The production base keeps
the upstream GPU device detection.

Local Windows CPU Playwright imported and reopened both workflows with no
unexplained changes to tracked representation, equivalent compiled prompts,
and the saved 93-quality JPEG configuration. This used a local PyAV shim
for unrelated media imports and the CPU schema fixture. An initial compiled
prompt exposed SeedVR2 positional mismatch where `lab` landed in the integer
prepend field. The pinned schema adjustment keeps the optional temporal
fields ahead of the color selector, restoring 0, 0 and lab on both imports.
The exact core default `flow` accounts for the added AuraFlow selector.
No workflow source bytes were changed for either correction.

The local OpenCV/import smoke, 23 downloader tests and eight release-gate tests
passed. The downloader fixtures cover private-HF identity and token isolation
through redirects, separate character and fixed publication, multi-range
assembly, stalled/slow progress, next-byte recovery and digest rejection.
The GitHub Actions source passed actionlint.

The Linux Docker build, public RunPod interfaces, real GPU inference, private
Civitai access and deployment timing remain to be tested. The disk and
transfer budget are estimates. The release workflow publishes only after
its fresh browser evidence and runtime gates pass.
