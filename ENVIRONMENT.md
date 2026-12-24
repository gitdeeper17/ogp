Environment

Python
· Python >= 3.10 (tested on 3.13 in Termux and Colab).

Dependencies
· Termux: numpy>=1.26, pyyaml>=6.0.1, pytest>=8.2.2
· Colab: torch, numpy, scipy, pyyaml

Frozen protocol constants (v1.3-minimal)
· tau_m = 0.02, epsilon = 0.02, delta = 0.02
· 15 paired seeds, base_seed = 1,300,000 + b (b = 0..14)
· Wilcoxon one-sided, alpha = 0.05
· TOST: bootstrap 10,000, CI 90%
