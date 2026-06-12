import numpy as np
import matplotlib.pyplot as plt

# Sistema de 2 niveles: ε₁=0, ε₂=1
beta = np.linspace(0.1, 10, 500)
Z = 1 + np.exp(-beta)  # Z(β) = 1 + e^(-β)

plt.figure(figsize=(8, 5))
plt.plot(beta, Z, color='#2563eb', linewidth=2.5, label=r'$Z(\beta) = 1 + e^{-\beta}$')
plt.axhline(y=1, color='gray', linestyle='--', alpha=0.5, label=r'$Z \to 1$ (T → 0)')
plt.axhline(y=2, color='gray', linestyle=':', alpha=0.5, label=r'$Z \to 2$ (T → ∞)')
plt.xlabel(r'$\beta = 1/k_BT$', fontsize=13)
plt.ylabel(r'$Z(\beta)$', fontsize=13)
plt.title('Función de Partición — Sistema de 2 Niveles', fontsize=14)
plt.legend(fontsize=11)
plt.grid(True, alpha=0.3)
plt.xlim(0, 10)
plt.ylim(0.9, 2.1)
plt.tight_layout()
plt.savefig('particion_2niveles.png', dpi=150)
plt.show()
print("Gráfico guardado como particion_2niveles.png")
