# EvoGraph-R1 experimental data subsets

Reproducible **custom experimental subsets** of InfoSeek and Encyclopedic-VQA, plus their complete official compressed knowledge bases. This repository is a third-party data preparation release, not an official benchmark release or the EvoGraph-R1 authors' repository.

## Download

Download **all data assets, `release_manifest.json`, and `restore_release.py`** from the GitHub **Releases** page into one folder. Large files use numbered `.part0001`, `.part0002`, ... assets of at most 1 GiB. Keep their filenames unchanged. GitHub's automatic **Source code** ZIP/TAR downloads do **not** contain the data assets.

Requires Python 3.9 or newer; no third-party packages. Reassemble and check SHA256:

```bash
python restore_release.py
```

To also extract both dataset archives:

```bash
python restore_release.py --extract
```

The full Wiki KBs stay in their original `.gz` / `.zip` formats. They can be read as compressed streams or decompressed separately. Each restored KB filename indicates which dataset it belongs to; the association is also recorded in the manifest. Restoring keeps the downloaded parts; allow additional free disk space for restored files and extracted datasets.

## Included files

| Original file | Purpose |
|---|---|
| `InfoSeek-1.tar` | Selected InfoSeek questions, images, corpus, mapping, and statistics |
| `E-VQA-1.tar` | Selected E-VQA questions, images, corpus, mapping, and statistics |
| `Wiki6M_ver_1_0.jsonl.gz` | Complete official InfoSeek knowledge base |
| `encyclopedic_kb_wiki.zip` | Complete official E-VQA knowledge base |

Only images actually referenced by the selected splits are packaged. Temporary candidate caches and local machine configuration are excluded.

| Subset | Train | Val | Test | Referenced unique images | Initial corpus articles |
|---|---:|---:|---:|---:|---:|
| InfoSeek-1 | 5120 | 128 | 128 | 5376 | 1248 |
| E-VQA-1 | 5120 | 128 | 128 | 3560 | 2454 |

## Preparation and experimental scope

Seed: **42**. Original question, answer, image-byte and article content is preserved. Split image IDs, decoded pixel hashes, and question-record IDs are disjoint. Perceptual near-duplicate clustering was not performed. The initial `corpus.jsonl` is an article-key-deduplicated union of the selected questions' official article mappings; it is intended to build a shared graph, not to directly provide each question's mapped answer document during inference.

InfoSeek train samples come from official train, and custom val/test come from official val. This release reuses a previously prepared 5376-record subset that had a one-question-per-image selection rule. Its question-type field is an interrogative-prefix proxy, not an official answer-type annotation.

E-VQA uses a **custom repartition of official test image resources**, so it must not be reported as the official benchmark split. Of 5707 source records, 12 with multiple distinct official CSV evidence matches were conservatively excluded. From 5695 eligible records, 5376 are used and 319 are unused. Multiple questions for the same image are allowed within one split. Multi-article mappings for two-hop questions are preserved. Raw Arrow annotations are in `source_record`, and matched CSV annotations are in `official_record`.

Initial graph corpora were selected using official mappings from all three splits. This is a controlled setup with relevant-document prior. Use the same corpora and splits across methods; describe the full knowledge base used by external SEARCH separately. No benchmark performance is claimed by this data release.

## Original sources and attribution

* InfoSeek dataset and Wiki6M: https://github.com/open-vision-language/infoseek
* Encyclopedic-VQA dataset and knowledge base: https://github.com/google-research/google-research/tree/master/encyclopedic_vqa
* Original Wikipedia URLs and other attribution metadata are retained in article records and annotation mappings.

This packaging does not replace or relicense the upstream datasets, images, or Wikipedia-derived content. Their respective original licenses, notices, attribution requirements, and terms continue to apply. Refer to the official projects above for citations and usage terms.
