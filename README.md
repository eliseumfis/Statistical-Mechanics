# 📚 Statistical Mechanics - Curso Universitario

## 🎯 Propósito del Curso
Este curso cubre los fundamentos de la **Física Estadística**, comenzando con una base termodinámica, avanzando hacia la teoría cinética y culminando en la mecánica estadística clásica y cuántica. El objetivo es conectar el comportamiento microscópico de los sistemas de partículas con las propiedades macroscópicas observables (presión, temperatura, entropía, etc.).

## 📖 Estructura del Curso (Basada en `Contenidos curso.txt`)

El curso está dividido en **3 pruebas**, que agrupan los siguientes temas:

### 🔹 Prueba 1: Fundamentos Termodinámicos y Probabilidad
1.  **Termodinámica**
    *   Variables de estado, diferenciales y ecuaciones de estado.
    *   Leyes de la termodinámica.
    *   Funciones auxiliares (Energía libre, Entalpía, Potencial de Gibbs).
    *   Ecuaciones de Maxwell y relación de Gibbs-Duhem.
2.  **Probabilidad**
    *   Permutaciones y combinatoria.
    *   Definiciones generales.
    *   Teorema del Límite Central.

### 🔹 Prueba 2: Teoría Cinética y Fenómenos de Transporte
3.  **Teoría Cinética**
    *   Definiciones y Teorema de Liouville.
    *   Jerarquía BBGKY y Ecuación de Boltzmann.
    *   Teorema H e irreversibilidad.
    *   Propiedades de equilibrio.
    *   **Leyes de conservación:** Masa, momento lineal y ondas de sonido.
    *   **Fenómenos de transporte:** Difusión, conducción de calor, viscosidad y ecuaciones de Navier-Stokes.

### 🔹 Prueba 3: Mecánica Estadística (Clásica y Cuántica)
4.  **Mecánica Estadística Clásica**
    *   Ensembles (Micro-canónico, Canónico, Gibbs canónico).
    *   Resultados termodinámicos (Leyes Cero, Primera, Segunda).
    *   Aplicaciones: Sistema de 2 niveles, Gas ideal.
    *   Paradoja de Gibbs y entropía de mezcla.
    *   Fluctuaciones y función de partición.
5.  **Mecánica Estadística Cuántica**
    *   Bosones y Fermiones.
    *   Gases ideales: Bose (condensación), Fermi, fotones y fonones.

## 📚 Material de Estudio y Referencias

El curso se basa en los siguientes recursos ubicados en la carpeta `Bibliografías/`:

*   **📕 Libro de texto principal:**
    *   `Kerson Huang - Introduction to statistical physics (2001).pdf`
    *   *Nota:* Este libro (Huang) es la referencia central. Su estructura (Capítulos 1-13) mapea casi perfectamente con el temario (Termo -> Cinética -> Ensembles).

*   **📑 Bibliografía Complementaria:**
    *   `basic_thermo.pdf`: Refuerzo de conceptos termodinámicos (Prueba 1).
    *   `Historia-Mec-Estadística.pdf`: Contexto histórico.
    *   `Mehran Kardar - Statistical physics of particles.pdf`: Texto alternativo avanzado.
    *   `TimeArrow-Lebowitz.pdf`: Discusión sobre irreversibilidad y flecha del tiempo (Relacionado con Teorema H).
    *   `plan_clase_a_clase_mecanica_estadística`: Guía docente.

## 🗂️ Material de Clase y Ejercicios (Por Prueba)

### 📁 Prueba 1
*   **Exámenes:** `Examenes/Primera_Prueba_Mec_Estadistica.pdf`, `Examenes/Solucion-Primera-Prueba-ME.pdf`.
*   **Ejercicios:** `Ejercicios/Tarea_1_ME-1.pdf`, `Ejercicios/Ejercicios_01_Mec_Estadistica.pdf`.
*   **Teoría:** `Teoria/Introduction.pdf` (Intro a la termodinámica), `Teoria/thermo-laws_compressed.pdf`.
*   **Clases:** `Clases/Lectura 2da semana.pdf`, `Clases/CamScanner 02-04-2024 18.25-1.pdf`.

### 📁 Prueba 2
*   **Exámenes:** `Examenes/Prueba_2_ME_2026_Solucion.pdf`.
*   **Ejercicios:** `Ejercicios/Ejercicios_2___ME.pdf`, `Ejercicios/Ejercicios_ME_4.pdf`.
*   **Teoría:** `Teoria/liouville-theorem.pdf` (Teorema de Liouville), `Teoria/Teoría_cinetica__hidrodinámica.pdf`, `Teoria/swendsen2008.pdf`.
*   **Clases:** `Clases/mec-estadistica-2clases.pdf`.

### 📁 Prueba 3
*   **Ejercicios:** `Ejercicios/Ejercicios_ME_4.pdf`, `Ejercicios/Guia_ejericicos_Mec_estadistica.pdf`.
*   **Teoría:** `Teoria/Huang_Ch12_Canonical_Ensemble.pdf`.
*   **Clases:** `Clases/Prueba3_mec_estadistica_2clases.pdf`, `Clases/mec-estadistica-2clases.pdf`.

### 📁 Código y Recursos
*   **Código:** `Codigo/maxwell_boltzmann.py`, `Codigo/grafico_particion.py`.
*   **Imágenes:** `Imagenes/maxwell_boltzmann_300K.png`, `Imagenes/particion_2niveles.png`, `Imagenes/WhatsApp Image 2026-03-27 at 20.13.49.jpeg`.
*   **Resúmenes:** `Resumenes/Huang_Ch5-12_summary.pdf`.

## 🤖 Nota para el uso con IA Local

Al procesar este curso, se recomienda seguir este orden lógico para asegurar la coherencia de los conceptos:

1.  **Base:** Repasar `Contenidos curso.txt` para tener el mapa general.
2.  **Termodinámica (Prueba 1):** Usar `Kerson Huang - Capítulos 1 al 4` + apuntes de `Prueba 1/Clases/Lectura 2da semana.pdf`.
3.  **Teoría Cinética (Prueba 2):** Usar `Kerson Huang - Capítulos 5 al 7` + la sección de Fenómenos de Transporte.
4.  **Mecánica Estadística (Prueba 3):** Usar `Kerson Huang - Capítulos 8 al 13` (Incluye Fermi, Bose y Ensambles).
5.  **Ejercitación:** Las carpetas `Prueba 1/`, `Prueba 2/`, `Prueba 3/` contienen subcarpetas `Examenes/`, `Ejercicios/`, `Teoria/`, `Clases/` con el material práctico y soluciones oficiales.

**Contexto importante:** El libro de Huang utiliza un enfoque que va de lo fenomenológico (Termodinámica) a lo microscópico (Mecánica Estadística), culminando en aplicaciones modernas como la superfluidez y el ruido de Nyquist (si se cubren los capítulos finales).