---
license: mit
language:
  - en
  - zh
pipeline_tag: text-generation
library_name: transformers
tags:
  - internlm
  - sage-evolve
  - self-improvement
  - post-training
  - mixture-of-experts
  - long-context
---

<div align="center">

<p align="center">
  <img src="assets/sageevolve-banner.gif" alt="Sage Evolve cover banner" width="760">
</p>

<h1 align="center">Sage-Evolve-35B</h1>

<p align="center">
  <b>A Self-Evolving Model Driven by Black-Box Dynamic Observation</b><br>
  Shanghai Artificial Intelligence Laboratory
</p>

<p align="center">
  🌐 <a href="https://sage-evolve.github.io/">Project Page</a> &nbsp; | &nbsp;
  💻 <a href="https://github.com/InternLM/Sage-Evolve">GitHub</a> &nbsp; | &nbsp;
  📄 Technical Report <i>(Coming Soon)</i> &nbsp; | &nbsp;
  🤗 <a href="https://huggingface.co/collections/internlm/sage-evolve">HF Collection</a> &nbsp; | &nbsp;
  📜 <a href="#license">MIT License</a>
</p>

</div>

---

## Introduction

**Sage-Evolve-35B** is a 35B-parameter Mixture-of-Experts (MoE) language model evolved through **Sage Evolve 1.0**, an automated post-training self-evolution framework driven by **black-box dynamic capability observation**. Given explicit capability objectives, autonomous research agents run a continuous, verifiable loop of **`diagnosis → planning → data construction → training → outcome validation`** to iteratively advance model capabilities.

To sustain genuine capability growth, Sage Evolve reshapes post-training evaluation along three dimensions: (1) **from static test sets to dynamic task banks**—triggering task-bank updates whenever model progress hits a plateau so that observation evolves alongside model performance and preserves discriminative power against test saturation; (2) **from aggregate benchmarks to a fine-grained capability matrix**—pinpointing coverage blind spots and saturated skills across a multidimensional matrix rather than over-optimizing toward a single benchmark; and (3) **from white-box access to black-box isolation**—concealing test items, task-construction strategies, and scoring details to keep observation independent of training feedback, eliminating sample memorization and targeted score gaming at the root. Working in concert, these three shifts transform evaluation from an optimizable module within the training loop into a protected, independently traceable post-training infrastructure component.

<div align="center">
  <img src="assets/framework_overview.png" alt="Sage Evolve architecture" width="720">
</div>

## Highlights

- **Dual-Loop Co-Evolution of Model and Observation.** Models are continually optimized to address diagnosed capability gaps. When improvement plateaus, the system transitions to the dynamic observation loop to expand coverage, raise task difficulty, and feed newly uncovered gaps back into the next round of model optimization alongside stable reference benchmarks.
- **Dynamic Capability Observation via Sage Atlas.** Moving from fixed tests to evolving task banks, **Sage Atlas** organizes evaluation through a multidimensional capability observation matrix—continually advancing coverage, discrimination, authenticity, task difficulty, and diversity across versions to close blind spots and scale challenges with model capabilities, while keeping evaluation details opaque to the training side.
- **Traceable Experiments & Reusable Skills.** Across iterations, the experiment tree records research hypotheses, strategy branches, replication checks, and gain calibration to separate isolated high scores from consistent improvements, consolidating verified methods into reusable skills.
- **Breakthrough Performance at 35B Scale.** Validated on a **35B total / 3B active** MoE architecture, **Sage-Evolve-35B** ranks first among comparable-scale models on **10 out of 14 benchmarks**, achieving substantial gains on long-context comprehension and competitive programming while matching or surpassing larger reference models.

---

## Evaluation Results

We evaluate **Sage-Evolve-35B** across **14 benchmarks** spanning four core categories: long-context tasks, instruction following, coding, and translation, writing & review. **Bold** indicates the best score overall across all models; <u>underline</u> indicates the best score among comparable-scale models.

<table>
  <thead>
    <tr>
      <th align="left">Benchmark</th>
      <th align="left">Description</th>
      <th align="right"><strong>Sage-Evolve-<br>35B</strong></th>
      <th align="right">Qwen3.5-<br>35B-Base</th>
      <th align="right">Qwen3.5-<br>35B-A3B</th>
      <th align="right">Qwen3.6-<br>35B-A3B</th>
      <th align="right">Qwen3.8-<br>27B</th>
      <th align="right">GLM-5.3-<br>Flash</th>
      <th align="right">DeepSeek-<br>V4.1-Flash</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td colspan="9"><strong>Long-Context Tasks</strong></td>
    </tr>
    <tr>
      <td>LongBench v2</td>
      <td>Long-Context Multitask Reasoning</td>
      <td align="right"><u>66.00</u></td>
      <td align="right">52.09</td>
      <td align="right">58.05</td>
      <td align="right">55.07</td>
      <td align="right">63.82</td>
      <td align="right">61.03</td>
      <td align="right"><strong>68.59</strong></td>
    </tr>
    <tr>
      <td>RULER 128K</td>
      <td>Effective Context Evaluation</td>
      <td align="right"><strong><u>97.78</u></strong></td>
      <td align="right">87.70</td>
      <td align="right">97.50</td>
      <td align="right">97.30</td>
      <td align="right">97.50</td>
      <td align="right">89.10</td>
      <td align="right">93.83</td>
    </tr>
    <tr>
      <td>RULER 256K</td>
      <td>Extended Context Evaluation</td>
      <td align="right"><u>97.21</u></td>
      <td align="right">79.10</td>
      <td align="right">95.80</td>
      <td align="right">96.60</td>
      <td align="right">96.60</td>
      <td align="right">95.82</td>
      <td align="right"><strong>97.84</strong></td>
    </tr>
    <tr>
      <td>MRCR v2 (128K)</td>
      <td>Multi-Round Coreference</td>
      <td align="right"><strong><u>96.44</u></strong></td>
      <td align="right">28.89</td>
      <td align="right">73.31</td>
      <td align="right">91.53</td>
      <td align="right">91.53</td>
      <td align="right">83.81</td>
      <td align="right">92.48</td>
    </tr>
    <tr>
      <td>MRCR v2 (256K)</td>
      <td>Extended Multi-Round Coreference</td>
      <td align="right"><strong><u>95.84</u></strong></td>
      <td align="right">12.92</td>
      <td align="right">39.32</td>
      <td align="right">65.87</td>
      <td align="right">85.71</td>
      <td align="right">59.46</td>
      <td align="right">69.76</td>
    </tr>
    <tr>
      <td>AA-LCR</td>
      <td>Multi-Document Reasoning</td>
      <td align="right"><u>78.67</u></td>
      <td align="right">44.00</td>
      <td align="right">67.00</td>
      <td align="right">66.00</td>
      <td align="right">77.33</td>
      <td align="right">71.67</td>
      <td align="right"><strong>79.67</strong></td>
    </tr>
    <tr>
      <td>SummHay Joint</td>
      <td>Grounded Summarization</td>
      <td align="right"><u>58.32</u></td>
      <td align="right">10.29</td>
      <td align="right">26.07</td>
      <td align="right">27.41</td>
      <td align="right">42.16</td>
      <td align="right"><strong>61.30</strong></td>
      <td align="right">48.10</td>
    </tr>
    <tr>
      <td colspan="9"><strong>Instruction Following Tasks</strong></td>
    </tr>
    <tr>
      <td>AdvancedIF</td>
      <td>Rubric-Based Instruction Following</td>
      <td align="right">70.26</td>
      <td align="right">58.94</td>
      <td align="right">67.47</td>
      <td align="right"><u>73.21</u></td>
      <td align="right">69.80</td>
      <td align="right"><strong>73.27</strong></td>
      <td align="right">71.78</td>
    </tr>
    <tr>
      <td>IFBench</td>
      <td>Out-of-Domain Verifiable IF</td>
      <td align="right"><strong><u>84.20</u></strong></td>
      <td align="right">46.06</td>
      <td align="right">66.66</td>
      <td align="right">59.20</td>
      <td align="right">76.39</td>
      <td align="right">76.63</td>
      <td align="right">63.28</td>
    </tr>
    <tr>
      <td colspan="9"><strong>Coding Tasks</strong></td>
    </tr>
    <tr>
      <td>LiveCodeBench v6</td>
      <td>Competitive Programming</td>
      <td align="right"><u>86.86</u></td>
      <td align="right">69.14</td>
      <td align="right">70.29</td>
      <td align="right">71.43</td>
      <td align="right">86.29</td>
      <td align="right"><strong>88.00</strong></td>
      <td align="right"><strong>88.00</strong></td>
    </tr>
    <tr>
      <td>LiveCodeBench Pro</td>
      <td>Olympiad-Level Coding</td>
      <td align="right">81.16</td>
      <td align="right">50.14</td>
      <td align="right">49.15</td>
      <td align="right">60.91</td>
      <td align="right"><u>85.27</u></td>
      <td align="right">79.04</td>
      <td align="right"><strong>86.97</strong></td>
    </tr>
    <tr>
      <td colspan="9"><strong>Translation, Writing &amp; Review Tasks</strong></td>
    </tr>
    <tr>
      <td>HardMTBench</td>
      <td>Knowledge-Intensive ZH–EN MT</td>
      <td align="right">73.47</td>
      <td align="right">68.81</td>
      <td align="right">73.27</td>
      <td align="right"><u>74.00</u></td>
      <td align="right">72.85</td>
      <td align="right"><strong>74.22</strong></td>
      <td align="right">73.24</td>
    </tr>
    <tr>
      <td>WritingBench</td>
      <td>Long-Form Generative Writing</td>
      <td align="right">76.40</td>
      <td align="right">73.22</td>
      <td align="right">74.55</td>
      <td align="right">77.01</td>
      <td align="right"><u>78.93</u></td>
      <td align="right"><strong>79.90</strong></td>
      <td align="right">77.49</td>
    </tr>
    <tr>
      <td>RebuttalBench</td>
      <td>Academic Peer-Review Rebuttal</td>
      <td align="right"><u>88.69</u></td>
      <td align="right">83.19</td>
      <td align="right">83.31</td>
      <td align="right">88.14</td>
      <td align="right">87.14</td>
      <td align="right"><strong>90.60</strong></td>
      <td align="right">89.60</td>
    </tr>
  </tbody>
</table>

<details>
<summary><b>Evaluation Protocols &amp; Metric Details</b></summary>

1. **LongBench v2**: Evaluated via OpenCompass on all 503 multiple-choice questions (single run, max output 64K tokens, middle truncation for over-length inputs), reporting overall rule-matched accuracy.
2. **RULER (128K / 256K)**: Evaluated via OpenCompass across all 13 subtasks (1,300 examples per length tier, max output 256K tokens), reporting the arithmetic mean across subtasks using rule-based matching.
3. **MRCR v2 (128K / 256K)**: Evaluated via OpenCompass across 2-needle, 4-needle, and 8-needle settings (up to 128K and 128K–256K length ranges, max output 128K tokens), reporting the arithmetic mean of official character-sequence similarity scores across the three tiers.
4. **AA-LCR**: Evaluated via OpenCompass over all 100 questions across 3 independent runs (max output 64K tokens), judged by `Qwen3.8-Flash-Next` with the official AA-LCR grading template, reporting mean accuracy over 3 runs.
5. **SummHay Joint**: Evaluated under the official Full long-context protocol on all 92 tasks across 3 independent runs (max output 64K tokens); Coverage is scored per insight by `GPT-6-Luna` and Citation F1 by deterministic citation parsing, reporting the 3-run mean Joint Score.
6. **AdvancedIF**: Evaluated via OpenCompass on all 1,645 prompts across CIF, CC, and SS subsets (max output 64K tokens), graded per rubric criterion by `Qwen3.8-Flash-Next`, reporting the arithmetic mean of prompt-level strict accuracy across the three subsets.
7. **IFBench**: Evaluated via OpenCompass on all 294 prompts (single run, max output 128K tokens) with deterministic rule verification, reporting the arithmetic mean of prompt-level and instruction-level strict and loose accuracies.
8. **LiveCodeBench v6**: Evaluated via OpenCompass on all 175 coding problems (single run, max output 512K tokens) with sandboxed test execution, reporting `pass@1`.
9. **LiveCodeBench Pro**: Evaluated via OpenCompass on all 706 competitive programming problems (single run, max output 512K tokens) with sandboxed test execution, reporting `pass@1`.
10. **HardMTBench (XCOMET)**: Evaluated on 1,668 bidirectional Chinese–English Technology-domain samples (max output 64K tokens), scored with reference-based `Unbabel/XCOMET-XXL` and reporting overall mean score.
11. **RebuttalBench**: Evaluated under the official RAR-Direct protocol on 2,891 valid instances (single run, max output 64K tokens), scored across four dimensions by the official `Rebuttal-RM` reward model under the SYS4 protocol (raw 1–10 Mean Score scaled by 10× in the table above).
12. **WritingBench**: Evaluated under the official protocol on all 1,000 Chinese and English writing prompts (single run, max output 64K tokens), graded independently across 5 instance-specific criteria per prompt by `GPT-OSS-120B` and normalized to a 100-point scale.

</details>

---

## Self-Evolution Framework & Case Studies

**Sage-Evolve-35B** is evolved using the open-source **[Sage Evolve](https://github.com/InternLM/Sage-Evolve)** framework:

- **Multi-Harness & Multi-Trainer Architecture**: Supports 4 Agent CLIs (`Codex`, `Claude Code`, `OpenCode`, `DeepSeek`) and 5 open-source training backends (`XTuner`, `verl`, `slime`, `miles`, `AReaL`) with 10 modular domain skills.
- **Interactive Demonstrations**: Explore step-by-step capability trajectories and case replays on the [Sage Evolve Project Page](https://sage-evolve.github.io/):
  - **Textbook Navigation & Knowledge Application**: Navigates a multi-chapter mathematics textbook on demand, locates relevant theorems, and constructs a complete proof.
  - **Cross-Document Integration & Reasoning**: Cross-checks conflicting claims across 22 long-form policy and legal documents, verifying scope and distinguishing enacted regulations from reform proposals.

---

## Quick Start

### Sampling Parameters

We recommend using the following hyperparameters to ensure better results:

```python
top_p = 0.95
top_k = 50
min_p = 0.0
temperature = 0.8
```

### Serving

**Sage-Evolve-35B** can be deployed using any of the following LLM inference frameworks:

- [LMDeploy](https://github.com/InternLM/lmdeploy)
- [vLLM](https://github.com/vllm-project/vllm)
- [SGLang](https://github.com/sgl-project/sglang)

Detailed deployment examples for these frameworks are available in the [Model Deployment Guide](./deployment_guide.md).

---

## Citation

If you find **Sage-Evolve-35B** useful in your research or applications, please cite our work:

```bibtex
@misc{sageevolve,
  author       = {{InternLM}},
  title        = {{Sage Evolve: A Self-Evolving Post-Training Framework Driven by Blackbox Dynamic Observation}},
  version      = {0.1.0},
  year         = {2026},
  url          = {https://sage-evolve.github.io/}
}
```

---

## License

The code and model weights in this repository are released under the **[MIT License](LICENSE)**.
