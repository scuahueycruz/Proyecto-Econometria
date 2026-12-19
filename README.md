# Rendimiento de la escolaridad con variables instrumentales

**Econometría I, Facultad de Ciencias, UNAM · Semestre 2027-I**

**Equipo:** [Cuahuey Cruz Santiago Israel], [Sandoval Galvez Evelyn Mirari]

> **BORRADOR (16 dic).** Un asistente de IA redactó este primer borrador a partir de las
> salidas del cuaderno. La guía del curso pide que el razonamiento econométrico sea del
> equipo y que cada integrante pueda explicar cada línea: reescríbanlo con sus palabras,
> resuelvan cada **[DECIDAN]** y borren estos avisos antes de entregar. Todas las cifras
> salen de `resultados/cifras_del_texto.csv`, que genera el cuaderno.

## Pregunta empírica

¿Cuánto aumenta el salario por hora por cada año adicional de escolaridad, cuando la
escolaridad se instrumenta con haber crecido cerca de una universidad de cuatro años?

## Datos

| | |
|---|---|
| Fuente | Card (1995), conjunto CARD del paquete `wooldridge` de PyPI **[cita completa verificada contra la fuente]** |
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

Los errores estándar son robustos a heterocedasticidad. Es un corte transversal de
individuos y los datos no traen un identificador del lugar donde se asignó el
instrumento, así que no podemos agrupar a ese nivel. **[DECIDAN: ¿les basta esta
justificación? Mencionen que agrupar por región de 1966 daría sólo nueve grupos.]**

Como extensión, estimamos el modelo con dos instrumentos (`nearc4` y `nearc2`) para
hacer la prueba de sobreidentificación.

## Estrategia de identificación

**Relevancia.** Crecer cerca de una universidad abarata estudiar: se puede vivir en casa
y ahorrar en traslados. En la primera etapa, tener una universidad de 4 años cerca en
1966 se asocia con 0.32 años más de escolaridad (error estándar 0.085), con los demás
controles fijos. El estadístico F de los instrumentos excluidos es 14.1.
**[DECIDAN: comparen esa F con la regla de Staiger y Stock vista en `Clase_02`,
sección 7, y digan si lo consideran un instrumento fuerte. Si el margen les parece
justo, pueden agregar el intervalo de Anderson-Rubin de la sección 12.]**

**Exclusión.** El supuesto es que, una vez fijos la raza, la experiencia, la región y la
zona metropolitana de 1966 y de 1976, vivir cerca de una universidad sólo afecta el
salario de 1976 a través de los años de escuela. Hay dos amenazas principales:

1. Las universidades suelen estar en ciudades con mejores mercados de trabajo, y esos
   salarios más altos no se deben a la escuela. Los controles de zona metropolitana y
   región atienden una parte, pero no toda.
2. Las familias con más recursos o que valoran más la educación pueden elegir vivir
   cerca de una universidad, y transmitir a sus hijos otras ventajas que suben el salario.

**[DECIDAN: ¿cuál de las dos les preocupa más y por qué? Los datos traen la escolaridad
del padre y de la madre; agregarla como control sería una prueba de robustez, pero
cambia la ficha, así que es decisión de ustedes.]**

**Evidencia.** Con dos instrumentos, la prueba de Sargan no rechaza (estadístico 1.25,
p = 0.26). Esto sólo dice que `nearc4` y `nearc2` dan estimaciones compatibles entre sí;
si ambos violaran la exclusión en la misma dirección, la prueba no lo detectaría.

**Para quién vale el efecto.** 2SLS estima el efecto para quienes estudiaron más
porque tenían una universidad cerca, no para toda la población.

## Resultados principales

1. Con 2SLS, cada año adicional de escolaridad se asocia con un salario por hora
   14.1 % mayor (coeficiente 0.1315; intervalo de confianza al 95 % de 2.6 % a 26.8 %).
2. Con MCO, el rendimiento es 7.8 % por año (coeficiente 0.0747, error estándar 0.0036).
   La estimación por VI es mayor, pero mucho menos precisa: su error estándar es unas
   quince veces el de MCO.
3. La prueba de Wu-Hausman no rechaza que MCO y 2SLS sean iguales (p = 0.28). Con un
   intervalo tan ancho, eso no prueba que `educ` sea exógena: sólo dice que los datos no
   alcanzan para distinguir las dos estimaciones.

**[DECIDAN: ¿por qué VI sale mayor que MCO? Opciones vistas en clase: error de medida
en `educ` (sesgo de atenuación en MCO), un efecto local más alto para quienes cambian su
escolaridad por la cercanía, o una violación de la exclusión. Elijan cuál creen y
digan qué la apoya.]**

| | MCO | 2SLS (`nearc4`) | 2SLS (`nearc4`, `nearc2`) |
|---|:--:|:--:|:--:|
| Coeficiente de `educ` | 0.0747 | 0.1315 | 0.1571 |
| Error estándar robusto | 0.0036 | 0.0540 | 0.0524 |
| N | 3010 | 3010 | 3010 |

Fuente: `resultados/cuadro_principal.csv`.

## Verificación

1. **Dos implementaciones que deben coincidir.** Calculamos 2SLS a mano en dos etapas con
   `statsmodels` y con `IV2SLS` de `linearmodels`. Los coeficientes de `educ` coinciden
   con una diferencia del orden de 1e-13; el cuaderno se detiene si pasa de 1e-8. Los
   errores estándar del cálculo a mano no se usan, porque no corrigen por la primera etapa.
2. **Contraste con el número publicado.** Card (2001), *Econometrica* 69(5), cuadro II,
   p. 1146, reporta para Card (1995b) MCO 0.073 (0.004) y VI 0.132 (0.049).
   **[CONFIRMEN: abran esa página y comprueben las cifras antes de citarlas.]** Card trata
   la experiencia como endógena y controla por antecedentes familiares, así que su
   especificación no es la nuestra. Con una aproximación a la suya (sección 6c del
   cuaderno) obtenemos MCO 0.0723 (0.0037) y VI 0.1281 (0.0484): 0.0039 por debajo de lo
   publicado, una diferencia de menos de una décima de su error estándar. No coincide
   exactamente porque no reproducimos todas sus variables de antecedentes familiares.
   **[DECIDAN: si tienen el libro de Wooldridge, el ejemplo que usa estos datos con
   nuestra especificación exacta sería un segundo contraste; anoten la cifra impresa en
   `PUBLICADO_COEF` y `PUBLICADO_EE`, en la sección 6 del cuaderno.]**

## Cómo reproducir

```bash
git clone [url]
cd [carpeta]
pip install -r requirements.txt
python datos/descargar_datos.py
```

Después, ejecutar `codigo/01_estimacion_vi.ipynb` (Restart & Run All). Escribe
`resultados/cuadro_principal.csv` y `resultados/cifras_del_texto.csv`.

**Semilla aleatoria:** no hay aleatoriedad. **Python:** 3.13. **Tiempo:** menos de un minuto.

## Declaración del uso de inteligencia artificial

Usamos un asistente de IA (Claude) para preparar el esqueleto del repositorio, el
script de descarga, el cuaderno inicial y un primer borrador de este README.
**[Completen: qué revisaron, qué cambiaron y qué escribieron ustedes.]** Toda referencia
fue verificada contra la fuente real, y ningún número proviene de un modelo generativo:
todos salen de correr el cuaderno sobre los datos.

Lista de verificación de `05_Reproducibilidad`: **[recorrer y marcar
`lista_de_verificacion.md`]**.

## Contribuciones

| Integrante | Qué hizo |
|---|---|
| [nombre 1] | |
| [nombre 2] | |
| [nombre 3] | |

## Referencias

**[Sólo las que abrieron de verdad, cada una verificada.]** Como mínimo: Card (1995).
