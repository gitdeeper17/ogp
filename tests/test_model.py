import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))

import torch
import pytest
from ogp_pilot.model import (StateEncoder, pair_distance, pair_distance_matrix,
                   make_seed_bundle, build_encoders)


@pytest.mark.parametrize("input_dim", [2, 3])
def test_output_dim(input_dim):
    m = StateEncoder(input_dim=input_dim, latent_dim=8, seed=0)
    z = m(torch.randn(16, input_dim))
    assert z.shape == (16, 8) and torch.isfinite(z).all()


def test_pair_distance_nonneg_sym():
    m = StateEncoder(3, 8, seed=1)
    z = m(torch.randn(64, 3))
    assert pair_distance(z[3], z[17]).item() >= 0.0
    assert abs(pair_distance(z[3], z[17]).item()
               - pair_distance(z[17], z[3]).item()) < 1e-6


def test_pair_distance_matrix():
    m = StateEncoder(3, 8, seed=2)
    z = m(torch.randn(32, 3))
    M = pair_distance_matrix(z)
    assert M.shape == (32, 32)
    assert (M.diagonal() < 1e-6).all()
    assert (M - M.T).abs().max() < 1e-6


def test_self_distance_zero():
    m = StateEncoder(3, 8, seed=3)
    z = m(torch.randn(8, 3))
    for i in range(8):
        assert pair_distance(z[i], z[i]).item() < 1e-6


def test_architecture_conformance():
    m = StateEncoder(3, 8, seed=4)
    linears = [x for x in m.modules() if isinstance(x, torch.nn.Linear)]
    lns = [x for x in m.modules() if isinstance(x, torch.nn.LayerNorm)]
    relus = [x for x in m.modules() if isinstance(x, torch.nn.ReLU)]
    assert len(linears) == 3 and len(lns) == 2 and len(relus) == 2
    assert linears[-1].out_features == 8
    assert sorted({l.out_features for l in linears} - {8}) == [128]


def test_output_no_activation():
    m = StateEncoder(3, 8, seed=5)
    x = torch.randn(4, 3)
    cap = {}
    m.out.register_forward_hook(lambda _m, _i, o: cap.update(out=o))
    y = m(x)
    assert torch.equal(y, cap["out"])


def test_gradients_and_update():
    m = StateEncoder(3, 8, seed=7)
    opt = torch.optim.Adam(m.parameters(), lr=1e-3)
    before = [p.detach().clone() for p in m.parameters()]
    loss = ((m(torch.randn(64, 3)) - torch.randn(64, 8))**2).mean()
    loss.backward()
    for p in m.parameters():
        assert p.grad is not None and torch.isfinite(p.grad).all()
    opt.step()
    assert any(not torch.equal(a, b) for a, b
               in zip(before, [p.detach() for p in m.parameters()]))


def test_same_seed_same_init():
    a = StateEncoder(3, 8, seed=42); b = StateEncoder(3, 8, seed=42)
    for pa, pb in zip(a.parameters(), b.parameters()):
        assert torch.equal(pa, pb)


def test_different_seed_different_init():
    a = StateEncoder(3, 8, seed=42); b = StateEncoder(3, 8, seed=43)
    assert any(not torch.equal(pa, pb)
               for pa, pb in zip(a.parameters(), b.parameters()))


def test_seed_independent_of_global_rng():
    torch.manual_seed(0); a = StateEncoder(3, 8, seed=123)
    torch.manual_seed(999); b = StateEncoder(3, 8, seed=123)
    for pa, pb in zip(a.parameters(), b.parameters()):
        assert torch.equal(pa, pb)


def test_seed_bundle_deterministic():
    b1 = make_seed_bundle(123); b2 = make_seed_bundle(123)
    assert b1 == b2
    assert len({b1.q_data_seed, b1.c_data_seed,
                b1.q_model_seed, b1.c_model_seed}) == 4


def test_build_encoders_paired():
    bundle = make_seed_bundle(7)
    q1, c1 = build_encoders(bundle)
    q2, c2 = build_encoders(bundle)
    for p1, p2 in zip(q1.parameters(), q2.parameters()):
        assert torch.equal(p1, p2)
    for p1, p2 in zip(c1.parameters(), c2.parameters()):
        assert torch.equal(p1, p2)
