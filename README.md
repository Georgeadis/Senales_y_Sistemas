
# Materia: Señales y Sistemas - Actividad 2
## Simulación y Análisis de Señales con la Transformada de Fourier

**Autor:** Georgeadis Arias  
**Fecha:** Junio 2026  

---

## 1. Propósito del Código
El propósito principal de este software es realizar la simulación, visualización y análisis comparativo de señales elementales (enfocándose en el pulso rectangular) tanto en el **dominio del tiempo** como en el **dominio de la frecuencia**. 

A través de la implementación en Python, el programa permite:
* Comprender cómo una señal se descompone en sus componentes espectrales.
* Analizar de forma matemática y gráfica los cambios de magnitud y fase.
* Validar computacionalmente las propiedades teóricas de la Transformada de Fourier, específicamente la **propiedad de escalamiento temporal**.

---

## 2. Fundamentos Teóricos: El Cambio al Dominio de la Frecuencia

Al analizar una señal en el dominio de la frecuencia, se abandona la perspectiva temporal (cuándo ocurren los eventos) para examinar su composición espectral (qué tan rápido cambian los datos). 

### Transformación del Pulso Rectangular
En el dominio del tiempo, un pulso rectangular representa una transición abrupta e instantánea de amplitud. Al aplicar la Transformada de Fourier mediante el algoritmo FFT, esta señal discontinua cambia en el dominio de la frecuencia a una **función Sinc**:

$$\text{sinc}(f) = \frac{\sin(\pi f)}{\pi f}$$

Las esquinas perfectamente rectas del pulso en el tiempo requieren, matemáticamente, una suma infinita de frecuencias altas, las cuales se manifiestan como lóbulos secundarios decrecientes en el espectro de frecuencia.

### Validación de la Propiedad de Escalamiento
El código demuestra la relación inversa existente entre el tiempo y la frecuencia mediante la propiedad de escalamiento:

$$x(at) \iff \frac{1}{|a|}X\left(\frac{f}{a}\right)$$

* **Pulso Ancho:** Al durar más en el tiempo, sus variaciones son más lentas, generando un espectro de magnitud **angosto y concentrado** (menor requerimiento de ancho de banda).
* **Pulso Angosto:** Al comprimir la señal en el tiempo, el evento se vuelve sumamente abrupto. Esto provoca una **expansión masiva** en el dominio de la frecuencia, esparciendo la energía hacia componentes de frecuencia mucho más altas.

---

## 3. Requisitos del Sistema e Instalación
Para ejecutar el script de simulación `fourier_analysis.py`, es necesario contar con un entorno de Python 3 y las siguientes librerías científicas:

```bash
pip install numpy matplotlib scipy