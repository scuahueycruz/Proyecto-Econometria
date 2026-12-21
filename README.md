# Rendimiento de la escolaridad con variables instrumentales

**Econometría I, Facultad de Ciencias, UNAM · Semestre 2027-I**

**Equipo:** Cuahuey Cruz Santiago Israel, Sandoval Gálvez Evelyn Mirari

## Descripción del proyecto

Este proyecto analiza la relación entre la escolaridad y los salarios por hora en Estados Unidos, tomando como referencia el estudio de Card (1995). El objetivo es estimar cuánto cambia el salario por hora cuando una persona cursa un año adicional de educación.

Para realizar el análisis se utiliza la base de datos CARD, que contiene información de 3,010 hombres jóvenes. La variable dependiente es el logaritmo del salario por hora (lwage), mientras que la escolaridad (educ) es la variable explicativa de interés.

Debido a que la escolaridad puede estar relacionada con otros factores que también influyen en los salarios, se utiliza el método de variables instrumentales. Como instrumento principal se considera haber crecido cerca de una universidad de cuatro años (nearc4), con el propósito de identificar variaciones en la escolaridad que permitan estimar su efecto sobre los ingresos.

Se estiman modelos mediante mínimos cuadrados ordinarios (MCO) y mínimos cuadrados en dos etapas (MC2E), incorporando variables de control relacionadas con la experiencia laboral, características individuales y ubicación geográfica. Finalmente, se comparan los resultados y se realizan pruebas estadísticas para evaluar la relevancia del instrumento y los supuestos del modelo.

## Pregunta empírica

¿Cuánto aumenta el salario por hora por cada año adicional de escolaridad, cuando la
escolaridad se instrumenta con haber crecido cerca de una universidad de cuatro años?

## Hipótesis 
La hipótesis principal es que un año adicional de escolaridad tiene un efecto positivo sobre el salario por hora.

Sin embargo, la escolaridad puede presentar problemas de endogeneidad, debido a que existen características individuales y familiares que pueden influir tanto en los años de educación como en los ingresos laborales. Por ello, se plantea utilizar la cercanía a una universidad de cuatro años como instrumento para la escolaridad.

Se consideran las siguientes hipótesis:

Hipótesis de relevancia: haber crecido cerca de una universidad de cuatro años está relacionado positivamente con los años de escolaridad.

Hipótesis de efecto: un incremento en los años de escolaridad aumenta el salario por hora.

Hipótesis de exogeneidad: condicionando por las variables de control, la cercanía a una universidad de cuatro años no afecta directamente el salario por hora ni está relacionada con factores no observados que determinen los ingresos.

## Datos

| | |
|---|---|
| Fuente | Card (1995), conjunto CARD del paquete `wooldridge` de PyPI 
| Archivo | `datos/card.csv` (lo genera `datos/descargar_datos.py`) |
| Unidad de observación | Hombre de la cohorte joven del National Longitudinal Survey |
| N | 3010, sin faltantes en las variables usadas |
| Periodo | Salario y escolaridad de 1976; lugar de residencia de 1966 |

| Variable | Significado | Unidades |
|---|---|---|
| `lwage` | Logaritmo del salario por hora | log de centavos de dólar de 1976 |
| `educ` | Escolaridad | años |
| `nearc4` | Había una universidad de 4 años cerca en 1966 | 1 = sí |
| `nearc2` | Había una universidad de 2 años cerca en 1966 | 1 = sí |
| `exper`, `expersq` | Experiencia potencial (edad − educ − 6) y su cuadrado | años, años² |
| `black`, `smsa`, `south` | Raza, zona metropolitana y región sur en 1976 | 1 = sí |
| `smsa66`, `reg662`–`reg669` | Zona metropolitana y región en 1966 | 1 = sí |

## Modelo y estimador

```
lwage = b0 + b1·educ + b2·exper + b3·expersq + b4·black + b5·smsa + b6·south
        + b7·smsa66 + Σ g_k·reg66k + u
```

Estimamos `b1` por mínimos cuadrados en dos etapas (2SLS), con `nearc4` como instrumento
excluido de `educ`. Reportamos MCO como comparación porque es la alternativa obvia:
si la habilidad o el entorno familiar, que no observamos, afectan a la vez la
escolaridad y el salario, MCO mezcla el rendimiento de la escuela con esos factores.

Los errores estándar son robustos a heterocedasticidad. Se trata de un corte transversal de individuos y los datos no incluyen un identificador del lugar donde se asignó el instrumento, por lo que no podemos agrupar los errores estándar a ese nivel. Agrupar por región de 1966 daría solamente nueve grupos, lo que también limita la confiabilidad de la inferencia agrupada.

Como extensión, estimamos el modelo con dos instrumentos (nearc4 y nearc2) para realizar la prueba de sobreidentificación.

## Estrategia de identificación

Relevancia. Crecer cerca de una universidad puede reducir los costos de estudiar, ya que permite vivir en casa y ahorrar en traslados. En la primera etapa, tener una universidad de cuatro años cerca en 1966 se asocia con 0.32 años más de escolaridad (error estándar de 0.085), manteniendo constantes los demás controles. El estadístico F robusto de los instrumentos excluidos es 14.14.

Este resultado proporciona evidencia de relevancia del instrumento. Aunque el estadístico supera la regla de referencia habitual de 10, esto no garantiza por sí solo que el instrumento sea suficientemente fuerte. Por ello, la evidencia debe interpretarse con cautela.

Exclusión. El supuesto es que, una vez controladas la raza, la experiencia, la región y la zona metropolitana de 1966 y 1976, vivir cerca de una universidad solamente afecta el salario de 1976 a través de los años de escolaridad. Sin embargo, existen dos amenazas principales:

Las universidades suelen estar ubicadas en ciudades con mejores mercados de trabajo, por lo que los salarios pueden ser más altos independientemente de la escolaridad. Los controles de zona metropolitana y región atienden parcialmente este problema, pero no lo eliminan por completo.

Las familias con más recursos o que valoran más la educación pueden elegir vivir cerca de una universidad y transmitir a sus hijos otras ventajas que también aumenten sus salarios.

Estas amenazas muestran que la condición de exclusión no puede comprobarse directamente con los datos disponibles y debe considerarse una limitación de la estrategia de identificación.

Evidencia. Con dos instrumentos, la prueba de Sargan no rechaza la hipótesis nula de sobreidentificación (estadístico 1.25, p = 0.26). Esto indica que no se encuentra evidencia estadística suficiente para rechazar la validez conjunta de las restricciones de sobreidentificación. Sin embargo, la prueba no demuestra que ambos instrumentos sean válidos. Si los dos violaran la condición de exclusión en la misma dirección, la prueba podría no detectarlo. Además, el estadístico de Sargan utilizado no es robusto a heterocedasticidad.

Para quién vale el efecto. La estimación 2SLS identifica un efecto local para las personas cuya escolaridad cambia debido a la cercanía a una universidad, bajo los supuestos de identificación. Por lo tanto, no necesariamente representa el efecto para toda la población.

## Resultados principales

1. Con 2SLS, cada año adicional de escolaridad se asocia con un salario por hora
   14.1 % mayor (coeficiente 0.1315; intervalo de confianza al 95 % de 2.6 % a 26.8 %).
2. Con MCO, el rendimiento es 7.8 % por año (coeficiente 0.0747, error estándar 0.0036).
   La estimación por VI es mayor, pero mucho menos precisa: su error estándar es unas
   quince veces el de MCO.
3. La prueba de Wu-Hausman no rechaza que MCO y 2SLS sean iguales (p = 0.28). Con un
   intervalo tan ancho, eso no prueba que `educ` sea exógena: sólo dice que los datos no
   alcanzan para distinguir las dos estimaciones.

La diferencia entre el coeficiente de MCO y el de variables instrumentales puede relacionarse con distintos factores. Entre ellos se encuentran el posible error de medición en la escolaridad, que podría generar un sesgo de atenuación en MCO; la posibilidad de que el efecto sea diferente para las personas cuya escolaridad responde a la cercanía de una universidad; y una posible violación de la condición de exclusión. Los resultados por sí solos no permiten determinar cuál de estas explicaciones predomina.

| | MCO | 2SLS (`nearc4`) | 2SLS (`nearc4`, `nearc2`) |
|---|:--:|:--:|:--:|
| Coeficiente de `educ` | 0.0747 | 0.1315 | 0.1571 |
| Error estándar robusto | 0.0036 | 0.0540 | 0.0524 |
| N | 3010 | 3010 | 3010 |

Fuente: `resultados/cuadro_principal.csv`.

## Verificación

Dos implementaciones que deben coincidir. Calculamos 2SLS manualmente en dos etapas con statsmodels y mediante IV2SLS de linearmodels. Los coeficientes de educ coinciden con una diferencia del orden de (10^{-13}); el cuaderno se detiene si la diferencia supera (10^{-8}). Los errores estándar del cálculo manual no se utilizan, porque no corrigen por la estimación de la primera etapa.

Contraste con el número publicado. Card (2001), Econometrica, 69(5), cuadro II, p. 1146, reporta para Card (1995b) MCO 0.073 (0.004) y VI 0.132 (0.049). Esta referencia debe conservarse únicamente después de comprobar directamente las cifras en la publicación original.

Card trata la experiencia como endógena y controla por antecedentes familiares, por lo que su especificación no es idéntica a la nuestra. Con una aproximación a su especificación (sección 6c del cuaderno), obtenemos MCO 0.0723 (0.0037) y VI 0.1281 (0.0484). La estimación por VI queda 0.0039 por debajo del valor publicado, una diferencia menor que una décima de su error estándar. No coincide exactamente porque no reproducimos todas sus variables de antecedentes familiares.

Como segundo contraste, se puede utilizar el ejemplo de Wooldridge que trabaja con estos datos y verificar si corresponde a nuestra especificación. No debe incorporarse una cifra publicada hasta comprobarla directamente.

## Cómo reproducir

```bash
git clone [url]
cd [carpeta]
pip install -r requirements.txt
python datos/descargar_datos.py
```

**Semilla aleatoria:** no hay aleatoriedad. **Python:** 3.13. **Tiempo:** menos de un minuto.

## Declaración del uso de inteligencia artificial

Se utilizó un asistente de inteligencia artificial (Claude) como apoyo para la optimización del código y la revisión del proyecto, esto con la estrategia de entregar un código limpio, reducir el tiempo de procesamiento de información.
Y en cuanto a la revision se usó para poder darle una formalidad adecuada, y que nos a yudara a corroborar que todos los puntos de la rubrica se estuvieran cumpliando adecuadamente de acuerdo a las solicitudes.
Es importantes recalcar que las metodologia, la interpretación de los resultados y su análisis nos encargamos los integrantes del equipo.


## Contribuciones

| Integrante | Qué hizo |
|---|---|
| [Cuahuey Cruz Santiago Israel] |Búsqueda y consulta de información, preparación de datos, desarrollo del código y revisión de resultados. |
| [Sandoval Gálvez Evelyn Mirari] |Limpieza y preparación de datos, programación de las estimaciones econométricas, interpretación de resultados y redacción del documento. |

## Referencias

Card, D. (1995). Using Geographic Variation in College Proximity to Estimate the Return to Schooling. Journal of Political Economy, 103(1), 1–22.

Card, D. (2001). Estimating the Return to Schooling: Progress on Some Persistent Econometric Problems. Econometrica, 69(5), 1127–1160.

Wooldridge, J. M. (s. f.). wooldridge: 111 datasets from "Introductory Econometrics: A Modern Approach". Python Package Index (PyPI). 



