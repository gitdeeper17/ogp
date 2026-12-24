from __future__ import annotations
import math
from dataclasses import dataclass
from typing import Optional, Tuple

import numpy as np
import torch
import torch.nn as nn


class StateEncoder(nn.Module):
    def __init__(self, input_dim: int, latent_dim: int = 8,
                 hidden_dim: int = 128, seed: Optional[int] = None) -> None:
        super().__init__()
        self.input_dim = int(input_dim)
        self.latent_dim = int(latent_dim)
        self.hidden_dim = int(hidden_dim)
        self.layer1_lin = nn.Linear(self.input_dim, self.hidden_dim)
        self.layer1_ln  = nn.LayerNorm(self.hidden_dim)
        self.layer2_lin = nn.Linear(self.hidden_dim, self.hidden_dim)
        self.layer2_ln  = nn.LayerNorm(self.hidden_dim)
        self.out        = nn.Linear(self.hidden_dim, self.latent_dim)
        if seed is not None:
            self.reset_parameters(seed)

    def reset_parameters(self, seed: int) -> None:
        gen = torch.Generator().manual_seed(int(seed))
        for m in (self.layer1_lin, self.layer2_lin, self.out):
            fan_in = m.weight.size(1)
            bound = 1.0 / math.sqrt(fan_in)
            with torch.no_grad():
                m.weight.uniform_(-bound, bound, generator=gen)
                if m.bias is not None:
                    m.bias.uniform_(-bound, bound, generator=gen)
        for ln in (self.layer1_ln, self.layer2_ln):
            with torch.no_grad():
                ln.weight.fill_(1.0)
                ln.bias.fill_(0.0)
        self._init_seed = int(seed)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = torch.relu(self.layer1_ln(self.layer1_lin(x)))
        h = torch.relu(self.layer2_ln(self.layer2_lin(h)))
        return self.out(h)


def pair_distance(z1: torch.Tensor, z2: torch.Tensor) -> torch.Tensor:
    diff = z1 - z2
    return torch.sqrt(torch.clamp((diff * diff).sum(dim=-1), min=0.0))


def pair_distance_matrix(z: torch.Tensor) -> torch.Tensor:
    diff = z.unsqueeze(1) - z.unsqueeze(0)
    sq = (diff * diff).sum(dim=-1)
    return torch.sqrt(torch.clamp(sq, min=0.0))


@dataclass(frozen=True)
class SeedBundle:
    base_seed: int
    q_data_seed: int
    c_data_seed: int
    q_model_seed: int
    c_model_seed: int


def make_seed_bundle(base_seed: int) -> SeedBundle:
    ss = np.random.SeedSequence(int(base_seed))
    vals = [int(c.generate_state(1, dtype=np.uint32)[0]) for c in ss.spawn(4)]
    return SeedBundle(
        base_seed=int(base_seed),
        q_data_seed=vals[0], c_data_seed=vals[1],
        q_model_seed=vals[2], c_model_seed=vals[3],
    )


def build_encoders(bundle: SeedBundle, latent_dim: int = 8,
                   quantum_input_dim: int = 3,
                   classical_input_dim: int = 2
                   ) -> Tuple[StateEncoder, StateEncoder]:
    q = StateEncoder(quantum_input_dim, latent_dim, seed=bundle.q_model_seed)
    c = StateEncoder(classical_input_dim, latent_dim, seed=bundle.c_model_seed)
    return q, c


__all__ = ["StateEncoder", "pair_distance", "pair_distance_matrix",
           "SeedBundle", "make_seed_bundle", "build_encoders"]
