"""What does forbidding the classical record cost?"""
import numpy as np

rng = np.random.default_rng(1209)
X = rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8))
V = np.linalg.qr(X)[0]
P = V[:, :4] @ V[:, :4].conj().T
for m, expected in ((5, 0.), (6, .25), (7, .5)):
    def channel(A):
        Y = np.zeros((m, m), complex)
        Y[:-1, :-1] = A[:m-1, :m-1]
        Y[-1, -1] = np.trace(A[m-1:, m-1:])
        return Y
    total = 0.
    for A in (P, np.eye(8)-P):
        w, u = np.linalg.eigh(channel(A))
        null = u[:, w < 1.e-10]
        total += np.trace(null.conj().T@channel(np.eye(8)/8)@null).real
    assert abs(total-expected) < 1.e-10
    print(m, "levels", round(total, 8))
print("OK")
