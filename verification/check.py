"""Check ranks, posterior scores and a fixed compression using Gaussian frames."""
import itertools
import numpy as np

rng = np.random.default_rng(127)
for d in [4, 6, 8, 12]:
    h = d // 2
    for m in range(1, d + 1):
        subsets = list(itertools.combinations(range(d), m))
        counts = np.bincount(np.array(subsets).ravel(), minlength=d)
        assert np.allclose(counts * d / (m * len(subsets)), 1)
        for _ in range(16):
            v = rng.standard_normal((d, m)) + 1j*rng.standard_normal((d, m))
            q = np.linalg.qr(v)[0]
            c = q[:h].conj().T @ q[:h]
            w = q[h:].conj().T @ q[h:]
            assert np.allclose(c+w, np.eye(m), atol=1e-12, rtol=0)
            x = np.linalg.eigvalsh(c)
            assert np.sum(x < 1e-10) == max(m-h, 0)
            assert np.sum(x > 1-1e-10) == max(m-h, 0)
            score = (1+np.linalg.svd(c-w, compute_uv=False).mean())/2
            assert abs(score-np.maximum(x, 1-x).mean()) < 1e-12
print("Coordinate completeness, ranks and guessing scores verified.")
for g in [0.25, 0.5, 0.75]:
    a = 2*np.sqrt(g*(1-g))
    b = abs(1-2*g)
    atom = max(0, 2*g-1)/g
    t = (np.arange(100000)+0.5)*np.pi/200000
    v = a*np.sin(t)
    w = np.ones_like(t) if b == 0 else a*a*np.cos(t)**2/(1-v*v)
    assert abs(w.mean()/(2*g)+atom-1) < 1e-10
    bias = (a-b*np.arctan2(a,b))/(np.pi*g)+atom
    assert abs((v*w).mean()/(2*g)+atom-bias) < 1e-10
print("Spectral mass and bias quadrature verified.")
