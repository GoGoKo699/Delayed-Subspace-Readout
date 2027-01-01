"""The test computes the Haar second-moment identity from a finite orthonormal matrix basis and checks it against sampled projectors."""
import numpy as np
rng = np.random.default_rng(417)
d, m, r = 12, 3, 2
values = []
for j in range(3500):
    u = np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    a = 2*u[:,:d//2]@u[:,:d//2].conj().T-np.eye(d)
    w = np.einsum('iaja->ij',a[:m*r,:m*r].reshape(m,r,m,r))
    w -= np.trace(w)/m*np.eye(m)
    values.append(np.linalg.norm(w)**2)
total = 0.
for i in range(m):
    for j in range(m):
        f = np.zeros((m,m))
        f[i,j] = 1.
        f -= np.trace(f)/m*np.eye(m)
        total += np.linalg.norm(np.kron(f,np.eye(r)))**2
prediction = total*d/(d*d-1)
print(prediction, np.mean(values))
assert abs(total-(m*m-1)*r)<1e-9
assert abs(np.mean(values)/prediction-1)<.045
print("OK")
