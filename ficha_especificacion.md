# Ficha de especificación (borrador para que el equipo la revise)

> Borrador preparado como punto de partida. Cada decisión marcada con **[EQUIPO]**
> la tiene que revisar, justificar o cambiar el equipo antes de entregarla.

## 1. Pregunta empírica

¿Cuánto aumenta el salario por hora de un hombre joven en Estados Unidos por cada año
adicional de escolaridad, cuando la escolaridad se instrumenta con haber crecido cerca
de una universidad de cuatro años?

## 2. Datos

| | |
|---|---|
| Fuente | Card (1995), conjunto CARD tal como lo distribuye el paquete `wooldridge` (PyPI) |
| Archivo | `datos/card.csv`, generado por `datos/descargar_datos.py` |
| Unidad de observación | Hombre de la cohorte joven del National Longitudinal Survey (NLS), salario de 1976 |
| N esperado | 3010 **[EQUIPO: confirmar contra la fuente]** |

| Variable | Significado | Unidades |
|---|---|---|
| `lwage` | Logaritmo del salario por hora en 1976 | log de centavos de dólar de 1976 |
| `educ` | Años de escolaridad | años |
| `nearc4` | Creció cerca de una universidad de 4 años (1 = sí) | binaria |
| `nearc2` | Creció cerca de una universidad de 2 años (1 = sí) | binaria |
| `exper`, `expersq` | Experiencia potencial y su cuadrado | años, años² |
| `black`, `smsa`, `south` | Raza, zona metropolitana y región sur en 1976 | binarias |
| `smsa66`, `reg662`–`reg669` | Zona metropolitana y región de residencia en 1966 | binarias |

## 3. Modelo

```
lwage = b0 + b1·educ + b2·exper + b3·expersq + b4·black + b5·smsa + b6·south
        + b7·smsa66 + Σ g_k·reg66k + u
```

- **Estimador principal:** 2SLS, con `nearc4` como instrumento excluido de `educ`.
- **Alternativa obvia:** MCO. Se reporta para comparar y se discute por qué puede estar sesgado (habilidad omitida, error de medida en `educ`).
- **Errores estándar:** robustos a heterocedasticidad. **[EQUIPO: justificar; no hay en los datos un nivel de agrupamiento observable como el condado]**
- **Extensión:** 2SLS con `nearc4` y `nearc2`, para la prueba de sobreidentificación.

## 4. Supuesto de identificación (lo escribe el equipo)

- Relevancia: `nearc4` mueve `educ` después de condicionar en los controles. Evidencia: F de primera etapa.
- Exclusión: **[EQUIPO]** por qué crecer cerca de una universidad no afecta el salario de 1976 más que por la escolaridad, condicionando en región y zona metropolitana de 1966. Qué lo violaría (por ejemplo, mercados laborales locales mejores donde hay universidades, o familias que eligen dónde vivir).
- Interpretación: efecto local (LATE) para quienes la cercanía cambia su escolaridad.

## 5. Qué se reporta

1. MCO y 2SLS lado a lado, con N y errores estándar robustos.
2. Primera etapa: coeficiente de `nearc4` y F de instrumentos excluidos.
3. Wu-Hausman (exogeneidad de `educ`) y Sargan (con dos instrumentos).
4. El efecto en porcentaje, 100·b y 100·(exp(b) − 1), con intervalo al 95 %.
5. **Verificación:** (a) 2SLS a mano contra `linearmodels`, deben coincidir; (b) contraste contra la cifra publicada con la misma especificación, copiada de la fuente abierta por el equipo.

## 6. Signos esperados antes de estimar **[EQUIPO]**

| Coeficiente | Signo esperado | Por qué |
|---|---|---|
| `educ` | + (borrador) | Más escuela, más productividad y salario |
| `nearc4` en primera etapa | + (borrador) | Una universidad cerca abarata estudiar |
| `expersq` | − (borrador) | El salario crece con la experiencia, cada vez menos |

## 7. Qué NO hacer

- No descartar observaciones en silencio; contar faltantes.
- No agregar controles que no estén en esta ficha.
- No interpretar los errores estándar de la segunda etapa hecha a mano.
