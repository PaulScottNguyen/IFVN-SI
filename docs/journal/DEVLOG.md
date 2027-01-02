# IFVN-SI — Development Journal

## Table of Contents

<!-- DEVLOG_TOC_START -->
- [January 1, 2027 — GitHub TOC Anchor Compatibility Revisited](#january-1-2027--github-toc-anchor-compatibility-revisited)
- [January 1, 2027 — Regex-Based Pre-tokenization Implemented and Verified](#january-1-2027--regex-based-pre-tokenization-implemented-and-verified)
- [January 1, 2027 — GitHub TOC Anchor Compatibility Fixed](#january-1-2027--github-toc-anchor-compatibility-fixed)
- [January 1, 2027 — Byte Vocabulary Representation Improved](#january-1-2027--byte-vocabulary-representation-improved)
- [January 1, 2027 — README Improvements and Project Branding](#january-1-2027--readme-improvements-and-project-branding)
- [January 1, 2027 — Development Journal TOC Automation Debugged and Verified](#january-1-2027--development-journal-toc-automation-debugged-and-verified)
- [January 1, 2027 — Initial Byte Vocabulary Implemented](#january-1-2027--initial-byte-vocabulary-implemented)
- [January 1, 2027 — Documentation and Foundation Complete](#january-1-2027--documentation-and-foundation-complete)
<!-- DEVLOG_TOC_END -->

## Development History
<!-- DEVLOG_HISTORY_START -->

### January 1, 2027 — GitHub TOC Anchor Compatibility Revisited

#### Problem

After adding the pre-tokenization development entry and regenerating the Table of Contents, the newly generated TOC links stopped navigating correctly.

The issue occurred because the generated heading anchors differed between GitHub and the local HTML exporter.

#### Investigation

- Compared the generated TOC links with the actual heading IDs in exported HTML.
- Identified different whitespace normalization behavior between GitHub and the HTML exporter.
- The `\s` replacement generated separate hyphens for consecutive whitespace characters.
- The `\s+` replacement collapsed consecutive whitespace into a single hyphen.

#### Resolution

- Tested changing the whitespace replacement regex from `\s` to `\s+`.
- Confirmed that the change restored navigation in VS Code Preview and exported HTML.
- However, this change reintroduced the GitHub navigation incompatibility.
- Decided to prioritize GitHub compatibility because GitHub is the project's primary documentation platform.
- Restored the original GitHub-compatible implementation:

  `slug = re.sub(r"\s", "-", slug.strip())`

- Kept the local HTML exporter's different anchor behavior outside the project's requirements.

#### Lessons Learned

- Different Markdown renderers can generate different heading IDs from the same Markdown heading.
- A TOC generator must follow the anchor-generation rules of its primary publishing platform.
- Fixing compatibility with one renderer can introduce regressions in another.
- Verification must target the actual platform where the documentation will be published.

#### AI Assistance

AI assistance was used to investigate the anchor mismatch, compare generated links and heading IDs, and evaluate alternative whitespace normalization approaches. The developer tested the changes and selected GitHub compatibility as the project's priority.

#### January 1, 2027 — TOC Anchor Compatibility Debugging

While updating the development journal with the new pre-tokenization entry, another Table of Contents navigation issue occurred.

**Problem**

The newly generated TOC link did not navigate to its corresponding heading in VS Code Preview or exported HTML, even though the TOC generator successfully detected all seven entries.

**Investigation**

- Compared the generated TOC link with the actual HTML heading ID.
- Identified a mismatch caused by different whitespace normalization rules.
- The TOC generator used `\s` to replace each whitespace character individually, producing consecutive hyphens around removed punctuation.
- The HTML exporter collapsed consecutive whitespace into a single hyphen.

**Fix**

- Changed the whitespace replacement regex in `create_slug()` from `\s` back to `\s+`.
- Regenerated the Table of Contents using `scripts/update_devlog_toc.py`.
- Verified that the updated TOC links work in VS Code Preview and exported HTML.

**Verification Status**

- VS Code Preview: Passed.
- Exported HTML: Passed.
- GitHub: Pending verification after pushing the changes.

**Lessons Learned**

Different Markdown renderers may normalize heading whitespace differently. A generated TOC must be tested against each target renderer to ensure its links match the actual heading IDs.

**AI Assistance**

AI assistance was used to investigate the anchor mismatch, compare generated HTML links and heading IDs, and identify the whitespace normalization correction. The developer modified the script and verified the local navigation behavior.

### January 1, 2027 — Regex-Based Pre-tokenization Implemented and Verified

#### Objective

Implement the pre-tokenization component for the custom byte-level BPE tokenizer. The component must split input text into meaningful segments while preserving every character and maintaining compatibility with the selected GPT-4-style tokenization pattern.

#### Implementation

- Updated `pyproject.toml` to include `regex` as a project dependency.
- Created `src/ifvn_si/tokenizer/pre_tokenizer.py`.
- Selected regex-based pre-tokenization instead of whitespace-based splitting.
- Used the third-party `regex` package to support Unicode properties such as `\p{L}` and `\p{N}`, which are not supported by Python's built-in `re` module.
- Implemented the GPT-4-style `cl100k_base` pre-tokenization pattern.
- Implemented `validate_coverage()` to verify that regex matches cover the complete input without gaps or overlaps.
- Implemented `pre_tokenize()` to return matched text segments while checking that the original input is fully covered.
- Preserved whitespace, punctuation, line endings, contractions, and Unicode characters.

#### Reference Comparison

Created `docs/experiments/compare_cl100k.py` to compare the custom pre-tokenizer against the reference implementation provided by `tiktoken`.

- Retrieved the reference pattern from `tiktoken` for development-time comparison.
- Verified that the custom regex pattern is identical to the reference pattern.
- Compared token segmentation across 24 test inputs.
- Covered contractions, whitespace, newlines, numbers, punctuation, Vietnamese, Chinese, Japanese, emoji, and Unicode combining characters.
- Verified lossless reconstruction by joining the resulting segments and comparing them with the original input.

All 24 comparison cases passed.

#### Unit Testing

Created `tests/test_pre_tokenizer.py` to test the pre-tokenization implementation.

- Tested complete text coverage and missing characters.
- Tested empty input and newline handling.
- Tested Unicode input and invalid regex patterns.
- Tested GPT-4-style segmentation.
- Added parameterized edge cases covering contractions, whitespace, line endings, numbers, punctuation, Chinese text, emoji, and combining characters.
- Verified lossless reconstruction.

The complete project test suite passed:

- Byte vocabulary tests: 7 passed.
- Pre-tokenizer tests: 21 passed.
- **Total: 28 passed.**

#### Lessons Learned

- Pre-tokenization boundaries directly affect which byte sequences can be merged during BPE training.
- Unicode-aware regex support is important for multilingual text.
- Complete coverage is necessary to avoid silently losing whitespace or other characters.
- Reference comparison provides a useful way to validate tokenizer behavior beyond manually chosen expected outputs.
- The same pre-tokenization rules must eventually be used during both tokenizer training and inference.

#### AI Assistance

AI assistance was used to explain regex-based pre-tokenization, investigate Unicode regex behavior, guide the implementation of coverage validation, and review the reference comparison and unit tests. The developer implemented the code, conducted the experiments, and ran the tests.

### January 1, 2027 — GitHub TOC Anchor Compatibility Fixed

#### Problem
The automatically generated Table of Contents links worked in VS Code Preview and exported HTML but failed to navigate correctly on GitHub.

#### Cause
The slug generator collapsed consecutive whitespace into a single hyphen using `\s+`. GitHub preserves the separate spaces when generating heading anchors after removing punctuation, resulting in a mismatch.

#### Fix
- Changed the whitespace replacement regex from `\s+` to `\s`.
- Regenerated the Table of Contents.
- Verified that TOC navigation works across GitHub, VS Code Preview, and exported HTML.

#### Lessons Learned
Markdown renderers can generate heading anchors differently. Platform-specific behavior must be considered when generating links automatically.

#### AI Assistance
AI assistance was used to investigate the anchor mismatch, compare rendered HTML behavior, and identify the regex correction. The implementation and verification were performed by the developer.

### January 1, 2027 — Byte Vocabulary Representation Improved

#### Objective
Improve the initial byte vocabulary representation to support future Byte Pair Encoding (BPE) implementation.

#### Previous Implementation
The original vocabulary used an integer-to-integer mapping:

```python
vocab[i] = i
```

Although this correctly represented the initial 256 byte IDs, it did not explicitly represent token byte sequences.

#### Implementation
Changed the vocabulary representation to bytes-to-token-ID:

```python
vocab[bytes([i])] = i
```

Each initial vocabulary entry now uses:
- Key: A single-byte Python `bytes` object.
- Value: An integer token ID ranging from 0 to 255.

This representation supports future BPE merges, where multiple byte sequences can be combined into larger tokens and assigned new IDs.

#### Testing
Updated `tests/test_vocabulary.py` to verify the new representation.

Seven tests were executed successfully:

- Vocabulary size is exactly 256.
- First byte maps to token ID 0.
- Last byte maps to token ID 255.
- All token IDs are unique.
- All 256 single-byte sequences exist.
- Every vocabulary key is a `bytes` object.
- Every initial vocabulary key contains exactly one byte.

**Test result:** 7 passed in 0.05 seconds.

#### Development Environment
Resolved Python interpreter and package import configuration issues in VS Code.

Configured the project to be importable from its `src` layout and verified that pytest runs using the project's virtual environment.

#### Lessons Learned
- Vocabulary representation should accommodate future BPE merges.
- Python `bytes` objects are different from strings containing byte representations.
- A vocabulary maps token representations to IDs; it does not need to use the same data type for both.
- Testing key types and lengths helps verify the vocabulary's structural correctness.
- Editable package installation makes source packages accessible during development.

#### AI Assistance
AI assisted with architectural discussion, vocabulary representation recommendations, test design, and Python environment troubleshooting. The developer implemented the changes and executed the tests to verify correctness.

### January 1, 2027 — README Improvements and Project Branding

#### Objective

Improve the IFVN-SI repository's presentation, documentation accessibility, and visual identity before the next Git commit.

#### README Improvements

- Added a dedicated documentation section linking to the project's documentation files.
- Updated the development roadmap to reflect completed and pending work.
- Added repository badges for the Apache 2.0 license, Python, PyTorch, and development status.
- Explored GitHub repository statistics badges for repository size, commits, and contributors.
- Improved the README's overall organization and presentation.

#### Visual Identity and Logo

- Created an original IFVN-SI logo using Canva.
- Established a neon futuristic visual direction using multicolor gradients against a dark background.
- Refined the geometric monogram with neon glow effects.
- Chose PNG as the primary logo format to preserve the original gradients and visual effects.
- Discussed high-resolution exports and transparent backgrounds for flexible use.

#### README Logo Integration

- Designed a two-column header layout.
- Positioned the square logo on the left.
- Reserved the right side for the project name, full name, and description.
- Discussed displaying the high-resolution PNG at a larger size without unnecessarily reducing the source image resolution.

#### Additional Design Exploration

- Explored using ASCII art instead of a conventional image banner.
- Discussed the limitations of customizing GitHub's native website background, typography, and global CSS.
- Considered GitHub Pages as a possible future solution for a fully customized project website.
- Discussed copyright notices and the distinction between the repository's Apache 2.0 license and separately licensed logo artwork.

#### Lessons Learned

- PNG is suitable for gradient-heavy artwork and does not need to be converted into SVG.
- Display dimensions and original image resolution are two different things.
- A consistent visual identity should work across README files, icons, banners, and project documentation.
- GitHub README styling has limitations because repository owners cannot override GitHub's global interface CSS.
- Copyright and licensing decisions should distinguish original artwork from third-party design assets.

#### AI Assistance

AI assistance was used for:
- README organization and presentation suggestions.
- Badge and repository statistics recommendations.
- Logo design feedback and visual identity suggestions.
- PNG export and resolution guidance.
- README HTML layout suggestions.
- Copyright and licensing explanations.

The developer created the logo artwork in Canva and made the project-specific design decisions. AI assistance provided feedback and implementation guidance.

#### Validation Status

- README editing completed.
- Logo design created.
- Final repository review and Git verification pending.
- Changes have not yet been confirmed committed or pushed.

### January 1, 2027 — Development Journal TOC Automation Debugged and Verified

#### Objective
Ensure the development journal's Table of Contents is generated automatically from development history headings.

#### Implementation
- Reviewed `scripts/update_devlog_toc.py`.
- Investigated why the script detected zero development entries.
- Identified an incorrect Markdown heading-level check in `extract_headings()`.
- Updated the heading detection condition from `## ` to `### `.
- Adjusted the heading extraction offset from `line[3:]` to `line[4:]`.
- Preserved the existing TOC and development history markers.

#### Testing
Executed:

```powershell
python scripts/update_devlog_toc.py
```

Initial result:

```text
DEVLOG TOC updated: 0 entries.
```

After correcting the heading detection:

```text
DEVLOG TOC updated: 2 entries.
```

Verified that the script successfully detected both development history entries and generated their corresponding Markdown links.

#### Engineering Lessons
- Markdown heading levels must match the document structure expected by automation scripts.
- Incorrect string-prefix checks can silently produce incomplete results without raising errors.
- Automated documentation should be tested against the actual structure of its input files.
- Small, targeted fixes are preferable when the underlying implementation is otherwise correct.

#### AI Assistance
AI assisted with debugging the heading detection logic, explaining the cause of the issue, and recommending the minimal correction. The project developer inspected the script, applied the correction, and executed the verification command.

### January 1, 2027 — Initial Byte Vocabulary Implemented

#### Objective
Implement the initial vocabulary for IFVN-BPE, containing all 256 possible byte values.

#### Implementation
- Created `src/tokenizer/vocabulary.py`.
- Implemented `build_byte_vocabulary()`.
- Assigned each byte value (0–255) its corresponding unique token ID.
- Created `tests/test_vocabulary.py`.

#### Testing
Executed:

```powershell
python -m pytest tests/test_vocabulary.py -v -s
```

Results:
- 5 tests collected.
- 5 tests passed.
- Verified vocabulary size, first and last byte mappings, token ID uniqueness, and complete byte-value coverage.

#### Engineering Lessons
- Vocabulary mappings must remain deterministic.
- Token IDs must remain compatible with the model's learned embedding table.
- Automated tests verify important vocabulary invariants.

#### AI Assistance
AI provided conceptual explanations, implementation guidance, and code review. The vocabulary implementation and test code were written by the project developer.

### January 1, 2027 — Documentation and Foundation Complete

#### Completed

- Established the project documentation system.
- Created the development journal.
- Consolidated AI assistance and technical decisions
  into DEVLOG.md.
- Created experiment tracking directory.
- Added Git directory placeholders using .gitkeep.
- Finalized initial repository organization.

#### 1. Objective

Establish the initial development environment, repository organization, and documentation structure for IFVN-SI (imfriendlyvn-Super Intelligence).

The objective was to create a maintainable foundation before beginning implementation of the model's core components.

This includes preparing the development environment, organizing the source code structure, establishing project documentation, and verifying that the available hardware can be accessed through PyTorch.

#### 2. Project Overview

IFVN-SI is an independent language model engineering project intended to provide hands-on experience with the internal components of a modern autoregressive language model.

The project is intended to explore and implement fundamental concepts including:

- Text tokenization and byte-level Byte Pair Encoding (BPE).
- Neural network embeddings.
- Transformer architecture.
- Causal self-attention.
- Feed-forward neural networks.
- Autoregressive language modeling.
- Model training and evaluation.
- Text generation and inference.

The project emphasizes understanding and implementing the underlying algorithms rather than relying entirely on prebuilt language model implementations.

#### 3. Repository and Documentation Setup

**Completed work:**

- Established the GitHub repository.
- Selected the Apache License 2.0.
- Created the initial project directory structure.
- Established the main README.md.
- Created the development journal at `docs/journal/DEVLOG.md`.
- Created the experiment tracking directory at `docs/experiments/`.
- Added `.gitkeep` placeholders to preserve otherwise empty directories in Git.
- Consolidated development decisions and AI assistance documentation into the development journal.

The documentation approach uses DEVLOG.md as the central chronological record of engineering progress, technical decisions, experiments, problems, lessons learned, and AI assistance.

Technical documentation will be maintained separately when detailed explanations of individual components are needed.

#### 4. Development Environment

**Operating System:** Windows  
**Shell:** PowerShell  
**Programming Language:** Python 3.13.14  
**Project Directory:** `D:\GITHUB\IFVN-SI`

**Hardware configuration:**

| Component | Specification |
|---|---|
| GPU | NVIDIA GeForce RTX 4060 |
| GPU Memory | 8 GB VRAM |
| System Memory | 16 GB DDR5 |
| Deep Learning Framework | PyTorch 2.16.0+cu135 |
| Reported CUDA Version | 13.5 |

The Python `py` launcher was unavailable in the environment. The standard `python` command is used instead.

A project-specific Python virtual environment (`.venv`) was established to isolate project dependencies.

#### 5. Hardware and Framework Verification

PyTorch was installed and successfully imported.

The following environment checks were performed:

- PyTorch version detection.
- CUDA availability detection.
- NVIDIA GPU device identification.

**Observed results:**

- PyTorch version: `2.16.0+cu135`
- `torch.cuda.is_available()`: `True`
- Detected GPU: NVIDIA GeForce RTX 4060

These checks establish that PyTorch recognizes the available CUDA-enabled GPU.

**Verification limitation:**

CUDA availability and GPU detection do not, by themselves, establish that model training or GPU computations have been successfully executed.

A dedicated GPU computation smoke test and subsequent training benchmarks remain separate verification tasks.

#### 6. Initial Architecture Direction

The initial architectural direction is a decoder-only Transformer using autoregressive next-token prediction.

The preliminary design targets discussed during project planning are:

| Parameter | Initial Target |
|---|---:|
| Vocabulary size | 8,192 |
| Transformer layers | 6 |
| Attention heads | 6 |
| Embedding dimension | 384 |
| Context length | 512 |
| Feed-forward dimension | 1,536 |
| Estimated parameter count | Approximately 14 million |

The tokenizer is planned as a custom byte-level BPE implementation.

**Important:** These values are preliminary design targets, not a finalized or validated model configuration. Parameter count, memory requirements, and training feasibility must be evaluated before committing to the architecture.

The available GPU memory and system memory will be considered when selecting training configurations.

#### 7. Engineering Decisions

| Decision | Reason |
|---|---|
| Use a decoder-only Transformer | Aligns with the goal of implementing autoregressive language modeling. |
| Develop a custom byte-level BPE tokenizer | Provides practical understanding of tokenization and vocabulary construction. |
| Use PyTorch | Provides tensor operations and GPU acceleration for model development. |
| Maintain a dedicated virtual environment | Isolates project dependencies. |
| Consolidate engineering history into DEVLOG.md | Keeps development progress, decisions, and AI attribution in one chronological record. |
| Use Git and GitHub for version control | Maintains project history and an online repository backup. |

These decisions establish the initial direction and may be revised when implementation or experiments provide new evidence.

#### 8. AI Assistance and Attribution

**AI-assisted activities:**

- Discussed the initial project architecture and implementation roadmap.
- Received guidance on repository organization and documentation structure.
- Received explanations and recommendations concerning the development environment.
- Received assistance establishing the development workflow and Git practices.

**Independent implementation and verification:**

The repository setup, project organization, and environment configuration were carried out as part of the project setup process.

The specific division of independently performed work and AI-assisted implementation should be recorded more precisely as individual engineering milestones are completed.

No completed tokenizer, neural network, or training implementation is claimed in this entry.

#### 9. Lessons Learned

- Establishing a reproducible development environment is an important prerequisite for machine learning development.
- CUDA availability should be distinguished from successful GPU computation.
- Hardware constraints must influence architecture and training decisions.
- A maintainable repository and development journal provide a foundation for tracking engineering progress.
- Preliminary architecture specifications should be treated as hypotheses until validated through implementation and experimentation.

#### 10. Current Project Status

**Completed:**

- Initial repository setup.
- Project directory organization.
- Initial documentation structure.
- Python virtual environment setup.
- PyTorch installation.
- CUDA availability and GPU detection verification.

**Not yet completed:**

- Dedicated GPU computation smoke test.
- Custom tokenizer implementation.
- Tokenizer unit tests.
- Model implementation.
- Training pipeline.
- Model evaluation and generation.

#### 11. Next Objective

Begin development of **IFVN-BPE**, the custom byte-level Byte Pair Encoding tokenizer.

The initial learning and implementation roadmap is:

1. Understand tokenization and numerical text representations.
2. Study UTF-8 encoding and byte representations.
3. Understand the Byte Pair Encoding algorithm.
4. Design the tokenizer vocabulary.
5. Implement pre-tokenization.
6. Implement text encoding.
7. Implement text decoding.
8. Implement tokenizer serialization.
9. Develop unit tests and verify edge cases.
10. Investigate performance and optimization.

The implementation will prioritize correctness, conceptual understanding, and testing before optimization.

---

**End of entry.**
<!-- DEVLOG_HISTORY_END -->