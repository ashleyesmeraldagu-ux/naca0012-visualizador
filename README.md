# naca0012-visualizador
NACA 0012 — Visualizador Aerodinámico Interactivo
# NACA 0012 — Visualizador Aerodinámico Interactivo

Simulador interactivo del comportamiento aerodinámico del perfil NACA 0012,
desarrollado en Python. Visualiza en tiempo real el campo de presión,
vorticidad, capa límite y nivel de presión sonora (SPL) al variar las
condiciones de vuelo.

## Requisitos

```bash
pip install numpy matplotlib
```

## Cómo ejecutar

```bash
python naca_visualizador_1.py
```

## Controles

Usa los sliders para ajustar en tiempo real:

| Parámetro | Rango |
|-----------|-------|
| Ángulo de ataque α | −2° a 25° |
| Velocidad del flujo | 20 – 71 m/s |
| Longitud de cuerda c | 0.025 – 0.22 m |
| Frecuencia sonora | 200 – 12,500 Hz |
| Espesor de capa límite δ* | 0.0001 – 0.01 m |

## Visualizaciones

- **Perfil + capa límite** — forma del ala y desarrollo de la capa límite
- **Campo de presión** — distribución de presión y trayectorias del flujo
- **Vorticidad TBL-TE** — remolinos generados en el borde de fuga
- **Mapa SPL** — nivel de ruido predicho en el espacio ángulo–Reynolds

## Modelo físico

- Número de Reynolds: `Re = ρ·v·c / μ`
- Número de Mach: `Ma = v / 343`
- SPL estimado mediante modelo BPM (Brooks, Pope & Marcolini, 1989)
- Datos de referencia: NASA RP-1218, UCI ML Repository

## Referencia

Brooks, T. F., Pope, D. S., & Marcolini, M. A. (1989).
*Airfoil self-noise and prediction*. NASA RP-1218.

---
UAEH – ICBI, LIFTA · Análisis Numérico · 2025
