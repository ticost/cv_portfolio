import matplotlib.pyplot as plt
import numpy as np
import os

# cria pasta se não existir
os.makedirs("imagens", exist_ok=True)

# CPU
cpu = np.random.randint(20, 90, 20)
plt.figure()
plt.plot(cpu)
plt.title("Uso de CPU - SRV-DC-001")
plt.xlabel("Tempo")
plt.ylabel("CPU %")
plt.savefig("imagens/cpu.png")
plt.close()

# Memória
mem = np.random.randint(30, 95, 20)
plt.figure()
plt.plot(mem)
plt.title("Uso de Memória - SRV-DC-001")
plt.xlabel("Tempo")
plt.ylabel("Memória %")
plt.savefig("imagens/memoria.png")
plt.close()

# Rede
rede = np.random.randint(10, 100, 20)
plt.figure()
plt.plot(rede)
plt.title("Tráfego de Rede")
plt.xlabel("Tempo")
plt.ylabel("Mbps")
plt.savefig("imagens/rede.png")
plt.close()

print("Imagens geradas com sucesso!")