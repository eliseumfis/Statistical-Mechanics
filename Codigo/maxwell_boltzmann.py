import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import k, N_A

T = 300
m_N2 = 28.0134e-3 / N_A

v = np.linspace(0, 1500, 1000)
f = 4 * np.pi * (m_N2 / (2 * np.pi * k * T))**(1.5) * v**2 * np.exp(-m_N2 * v**2 / (2 * k * T))

v_mp = np.sqrt(2 * k * T / m_N2)
v_avg = np.sqrt(8 * k * T / (np.pi * m_N2))
v_rms = np.sqrt(3 * k * T / m_N2)

plt.figure(figsize=(10, 6))
plt.fill_between(v, f, alpha=0.15, color='steelblue')
plt.plot(v, f, color='steelblue', linewidth=2)

for val, name, ls in [(v_mp, f'$v_{{mp}}$ = {v_mp:.0f} m/s', '--'),
                       (v_avg, f'$\\langle v \\rangle$ = {v_avg:.0f} m/s', '-.'),
                       (v_rms, f'$v_{{rms}}$ = {v_rms:.0f} m/s', ':')]:
    plt.axvline(val, color='crimson', linestyle=ls, linewidth=1.2, label=name)

plt.xlabel('Velocidad (m/s)', fontsize=13)
plt.ylabel('f(v)', fontsize=13)
plt.title('Distribución de Maxwell-Boltzmann — N$_2$, T = 300 K', fontsize=14)
plt.legend(fontsize=11)
plt.xlim(0, 1500)
plt.tight_layout()
plt.savefig('maxwell_boltzmann_300K.png', dpi=150)
plt.show()
