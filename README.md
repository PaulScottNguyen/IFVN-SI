# IFVN-SI

<table>
  <tr>
    <td width="40%" align="center" valign="middle">
      <img
        src="docs/assets/ifvn-si-logo.png"
        width="420"
        alt="IFVN-SI Logo"
      />
    </td>
    <td width="60%" valign="middle">
      <h1>IFVN-SI</h1>
      <h3>Imfriendlyvn-Super Intelligence</h3>
    </td>
  </tr>
</table>

```
          _____                    _____                    _____                    _____                    _____                    _____          
         /\    \                  /\    \                  /\    \                  /\    \                  /\    \                  /\    \         
        /::\    \                /::\    \                /::\____\                /::\____\                /::\    \                /::\    \        
        \:::\    \              /::::\    \              /:::/    /               /::::|   |               /::::\    \               \:::\    \       
         \:::\    \            /::::::\    \            /:::/    /               /:::::|   |              /::::::\    \               \:::\    \      
          \:::\    \          /:::/\:::\    \          /:::/    /               /::::::|   |             /:::/\:::\    \               \:::\    \     
           \:::\    \        /:::/__\:::\    \        /:::/____/               /:::/|::|   |            /:::/__\:::\    \               \:::\    \    
           /::::\    \      /::::\   \:::\    \       |::|    |               /:::/ |::|   |            \:::\   \:::\    \              /::::\    \   
  ____    /::::::\    \    /::::::\   \:::\    \      |::|    |     _____    /:::/  |::|   | _____    ___\:::\   \:::\    \    ____    /::::::\    \  
 /\   \  /:::/\:::\    \  /:::/\:::\   \:::\    \     |::|    |    /\    \  /:::/   |::|   |/\    \  /\   \:::\   \:::\    \  /\   \  /:::/\:::\    \ 
/::\   \/:::/  \:::\____\/:::/  \:::\   \:::\____\    |::|    |   /::\____\/:: /    |::|   /::\____\/::\   \:::\   \:::\____\/::\   \/:::/  \:::\____\
\:::\  /:::/    \::/    /\::/    \:::\   \::/    /    |::|    |  /:::/    /\::/    /|::|  /:::/    /\:::\   \:::\   \::/    /\:::\  /:::/    \::/    /
 \:::\/:::/    / \/____/  \/____/ \:::\   \/____/     |::|    | /:::/    /  \/____/ |::| /:::/    /  \:::\   \:::\   \/____/  \:::\/:::/    / \/____/ 
  \::::::/    /                    \:::\    \         |::|____|/:::/    /           |::|/:::/    /    \:::\   \:::\    \       \::::::/    /          
   \::::/____/                      \:::\____\        |:::::::::::/    /            |::::::/    /      \:::\   \:::\____\       \::::/____/           
    \:::\    \                       \::/    /        \::::::::::/____/             |:::::/    /        \:::\  /:::/    /        \:::\    \           
     \:::\    \                       \/____/          ~~~~~~~~~~                   |::::/    /          \:::\/:::/    /          \:::\    \          
      \:::\    \                                                                    /:::/    /            \::::::/    /            \:::\    \         
       \:::\____\                                                                  /:::/    /              \::::/    /              \:::\____\        
        \::/    /                                                                  \::/    /                \::/    /                \::/    /        
         \/____/                                                                    \/____/                  \/____/                  \/____/         
                                                                                                                                                      

```

### Imfriendlyvn-Super Intelligence

**Building a language model from the ground up.**

IFVN-SI is an independent machine learning project focused on designing, implementing, and training a decoder-only Transformer language model from random initialization.

The objective is to understand and implement the complete language-model development pipeline, starting with tokenization and numerical representations, progressing through Transformer architecture and pretraining, and ending with autoregressive text generation.

This project is being developed independently using Python and PyTorch, with an emphasis on understanding the underlying mathematics, architecture, and engineering behind modern large language models.

> IFVN-SI is a personal AI research and engineering project. Its name represents the project's identity and aspirations, not a claim of artificial general intelligence or superintelligence.

---

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/Framework-PyTorch-ee4c2c.svg)](https://pytorch.org/)
[![Status](https://img.shields.io/badge/Status-Early%20Development-orange.svg)](#status)
[![Build](https://img.shields.io/badge/Build-In%20Development-lightgrey.svg)](#development-approach)

## Project Highlights

- **From Scratch:** Model architecture and training developed from randomly initialized weights.
- **Custom Tokenizer:** Building an independent byte-level BPE tokenizer.
- **GPU Accelerated:** PyTorch and CUDA support.
- **Learning Driven:** Focused on understanding the mathematics and engineering behind language models.
- **Reproducible Development:** Experiments, implementation decisions, and testing documented throughout development.

## Project Goals

- Implement a custom Byte Pair Encoding (BPE) tokenizer.
- Develop token embeddings and positional representations.
- Implement multi-head causal self-attention.
- Build a decoder-only Transformer architecture.
- Train the model from randomly initialized weights.
- Develop a custom pretraining and evaluation pipeline.
- Implement autoregressive text generation.
- Experiment with model architecture, training strategies, and optimization.
- Publish reproducible experiments, checkpoints, and documentation.

## Architecture

The initial model is designed around a GPT-style decoder-only Transformer.

| Component | Initial configuration |
|---|---|
| Architecture | Decoder-only Transformer |
| Tokenizer | Custom byte-level BPE |
| Vocabulary size | 8,192 |
| Transformer layers | 6 |
| Attention heads | 6 |
| Embedding dimension | 384 |
| Feed-forward dimension | 1,536 |
| Context length | 512 tokens |
| Positional encoding | Learned |
| Embedding weights | Tied |
| Training objective | Next-token prediction |
| Initialization | Random |

**Target model:** IFVN-SI-14M (approximately 14 million parameters).

These are initial design targets and may change as development and experiments progress.

## Development Approach

IFVN-SI is being developed with an emphasis on implementing the underlying components rather than relying on a pretrained language model or pretrained weights.

**Technology stack**

- Python
- PyTorch
- CUDA
- NumPy
- Custom BPE tokenizer
- PyYAML
- TensorBoard

PyTorch will provide tensor operations, GPU acceleration, and automatic differentiation. The model architecture, tokenizer, training pipeline, and generation logic will be developed as part of this project.

## Hardware

**Initial development environment**

- GPU: NVIDIA GeForce RTX 4060
- GPU memory: 8 GB
- System memory: 16 GB DDR5

Training configurations will be adjusted according to available hardware resources.

## Documentation

Project documentation is maintained alongside the source code.

| Document | Description |
|---|---|
| [Development Journal](docs/journal/DEVLOG.md) | Chronological development history, engineering decisions, lessons learned, testing, and AI attribution. |
| [Architecture](docs/ARCHITECTURE.md) | Model architecture and design specifications. |
| [Tokenizer](docs/TOKENIZER.md) | Tokenizer design, algorithms, and implementation details. |
| [Training](docs/TRAINING.md) | Training methodology and configuration. |
| [Experiments](docs/EXPERIMENTS.md) | Experiment records and evaluation results. |
| [Dataset Documentation](data/README.md) | Dataset organization and preparation information. |

The development journal is the primary record of the project's engineering progress.

## Project Structure

The following structure is automatically generated from
the tracked files in this repository.

<!-- PROJECT_TREE_START -->
```text
IFVN-SI/
├── .github
│   └── workflows
│       ├── tests.yml
│       └── update-readme-tree.yml
├── .offline-markdown-preview
│   └── remote-images
│       └── ba021f3538261e847d8686fb.svg
├── .vscode
│   └── settings.json
├── configs
│   └── ifvn_si_14m.yaml
├── data
│   └── README.md
├── docs
│   ├── assets
│   │   └── ifvn-si-logo.png
│   ├── experiments
│   │   ├── .gitkeep
│   │   ├── compare_cl100k.py
│   │   └── utf8_experiment.py
│   ├── journal
│   │   └── DEVLOG.md
│   ├── ARCHITECTURE.md
│   ├── EXPERIMENTS.md
│   ├── TOKENIZER.md
│   └── TRAINING.md
├── outputs
│   └── .gitkeep
├── scripts
│   ├── update_devlog_toc.py
│   └── update_readme_tree.py
├── src
│   ├── ifvn_si
│   │   ├── __pycache__
│   │   │   └── __init__.cpython-313.pyc
│   │   ├── tokenizer
│   │   │   ├── __pycache__
│   │   │   │   ├── __init__.cpython-313.pyc
│   │   │   │   ├── pre_tokenizer.cpython-313.pyc
│   │   │   │   └── vocabulary.cpython-313.pyc
│   │   │   ├── __init__.py
│   │   │   ├── bpe.py
│   │   │   ├── encoding.py
│   │   │   ├── pre_tokenizer.py
│   │   │   └── vocabulary.py
│   │   └── __init__.py
│   └── ifvn_si.egg-info
│       ├── dependency_links.txt
│       ├── PKG-INFO
│       ├── requires.txt
│       ├── SOURCES.txt
│       └── top_level.txt
├── tests
│   ├── __pycache__
│   │   ├── test_pre_tokenizer.cpython-313-pytest-9.2.0.pyc
│   │   ├── test_tokenizer.cpython-313-pytest-9.2.0.pyc
│   │   └── test_vocabulary.cpython-313-pytest-9.2.0.pyc
│   ├── test_pre_tokenizer.py
│   ├── test_tokenizer.py
│   └── test_vocabulary.py
├── .gitattributes
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```
<!-- PROJECT_TREE_END -->

## Development Roadmap

- [x] Initial repository and development environment setup
- [x] Initial byte vocabulary implementation (256 byte values)
- [x] Initial byte vocabulary unit tests (5 passing)
- [x] Development journal and TOC automation
- [ ] Complete custom byte-level BPE tokenizer
  - [x] Initial byte vocabulary
  - [x] Pre-tokenization
  - [ ] BPE training and merge generation
  - [ ] Text encoding
  - [ ] Text decoding
  - [ ] Tokenizer serialization
  - [ ] Comprehensive tokenizer testing
- [ ] Dedicated GPU computation smoke test
- [ ] Dataset preparation and preprocessing
- [ ] Token embeddings and positional representations
- [ ] Causal self-attention
- [ ] Transformer decoder blocks
- [ ] Complete IFVN-SI architecture
- [ ] Training and optimization pipeline
- [ ] Initial pretraining experiment
- [ ] Checkpoint saving and restoration
- [ ] Text generation and inference
- [ ] Evaluation and performance analysis
- [ ] Documentation and model publication

## Experiments and Evaluation

Model development will be documented through reproducible experiments.

Planned measurements include:

- Training and validation loss
- Perplexity
- Training throughput
- Tokens processed
- GPU memory utilization
- Generation performance
- Model parameter count

Results will be published as experiments are completed. No performance or benchmark results are claimed before measurement.

## Project Philosophy

**Understand it. Build it. Train it. Improve it.**

The purpose of IFVN-SI is not simply to run an existing language model. It is to develop a deeper understanding of how language models work by building the essential components and training a model independently.

## Learning and Development Philosophy

IFVN-SI is developed through a hands-on,
understanding-first engineering approach.

Rather than relying on AI-generated implementations
or existing pretrained models, the project emphasizes
learning the underlying concepts, mathematics,
algorithms, and engineering principles.

AI tools are used as educational assistants for
technical explanations, implementation guidance,
code reviews, debugging, and architectural discussions.

The goal is to develop the knowledge and practical
skills required to independently design, implement,
train, evaluate, and improve language models.

## Status

**Early development — architecture and implementation in progress.**

No pretrained model is being used as the foundation of IFVN-SI.

## Repository Statistics

![GitHub repo size](https://img.shields.io/github/repo-size/PaulScottNguyen/IFVN-SI)
![GitHub last commit](https://img.shields.io/github/last-commit/PaulScottNguyen/IFVN-SI)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/PaulScottNguyen/IFVN-SI)
![GitHub contributors](https://img.shields.io/github/contributors/PaulScottNguyen/IFVN-SI)

## Author

**imfriendlyvn**

Independent AI and machine learning project.

GitHub: [imfriendlyvn](https://github.com/PaulScottNguyen)

---

*IFVN-SI — Imfriendlyvn-Super Intelligence.*