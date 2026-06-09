# Modelo: ¿El salario mínimo reduce el empleo juvenil?

> Ejemplo generado con `/build-model "¿El salario mínimo reduce el empleo juvenil?"`.
> Sirve de respaldo para demos en vivo.

## 0. Intuición económica

En un mercado de trabajo **competitivo**, un salario mínimo por encima del de equilibrio
reduce el empleo. Pero si el empleador tiene **poder de mercado** (monopsonio) —algo común
para jóvenes con poca movilidad y pocas opciones— el empleador ya está pagando *por debajo* de
la productividad marginal y contratando *poco*. Un salario mínimo moderado puede entonces
**aumentar** el empleo, hasta cierto punto. El signo del efecto no es teórico: es empírico, y
depende del **grado de concentración del mercado laboral**.

## 1. Setup

- **Agentes:** una firma (empleador) que contrata trabajo juvenil; los trabajadores ofrecen
  trabajo según una curva de oferta ascendente.
- **Variable de elección:** $L$, el nivel de empleo.
- **Parámetros:**
  - $p$ — precio del producto (normalizado, $p=1$).
  - $f(L)$ — función de producción, con $f'>0$, $f''<0$ (producto marginal decreciente).
  - $w(L)$ — curva de oferta inversa de trabajo: el salario necesario para atraer $L$
    trabajadores, con $w'(L)>0$ (poder de monopsonio) y $w''(L)\ge 0$.
  - $\bar{w}$ — salario mínimo legal (la política).

## 2. Supuestos

1. **(A1)** Un único empleador relevante (monopsonio puro). *Relajable:* oligopsonio con
   $N$ firmas; el poder de mercado decrece en $N$.
2. **(A2)** Producto marginal decreciente: $f''(L)<0$. *Estándar.*
3. **(A3)** Oferta de trabajo con pendiente positiva: $w'(L)>0$. Es el supuesto **clave**: si
   $w'(L)=0$ recuperamos competencia perfecta.
4. **(A4)** El salario mínimo es vinculante: $\bar{w}>w_m$ (el salario de monopsonio).

## 3. El problema

La firma elige $L$ para maximizar beneficios:

$$\max_{L}\; \pi(L) = f(L) - w(L)\,L.$$

## 4. Solución: condiciones de primer orden

**Sin salario mínimo.** Derivando e igualando a cero:

$$f'(L) = \underbrace{w(L) + w'(L)\,L}_{\text{costo marginal del trabajo } (MCL)}.$$

El producto marginal $f'(L)$ se iguala al **costo marginal del trabajo**, que excede al salario
porque contratar un trabajador más sube el salario de *todos*. La solución $L_m$ satisface
$f'(L_m) = w(L_m) + w'(L_m)L_m$, y el salario pagado es $w_m=w(L_m)$, con

$$f'(L_m) > w_m \quad\Rightarrow\quad \text{empleo y salario por debajo del competitivo.}$$

**Con salario mínimo $\bar{w}$.** El costo marginal del trabajo se vuelve **plano** en $\bar{w}$
mientras la firma quiera contratar hasta $L(\bar w)$ (la oferta a ese salario). La firma iguala

$$f'(L) = \bar{w} \quad\Rightarrow\quad L^*(\bar w) = (f')^{-1}(\bar w).$$

## 5. Estática comparativa

El efecto de subir el salario mínimo:

$$\frac{\partial L^*}{\partial \bar w} = \frac{1}{f''\big(L^*\big)} < 0 \quad\text{(en la rama }f'(L)=\bar w\text{)},$$

**pero** el punto de partida importa. Definamos el salario competitivo $w_c$ donde
$f'(L_c)=w_c=w(L_c)$. Entonces, comparado con el equilibrio de monopsonio $L_m$:

| Rango del salario mínimo | Efecto sobre el empleo | Signo |
|---|---|---|
| $w_m < \bar w < w_c$ | El mínimo corrige el poder de monopsonio | $L^*>L_m$ (**sube**) |
| $\bar w = w_c$ | Se alcanza el empleo competitivo | $L^*=L_c$ (máximo) |
| $\bar w > w_c$ | El mínimo supera la productividad | $L^*<L_c$ (**baja**) |

La relación empleo–salario mínimo tiene **forma de joroba**: sube y luego baja.

## 6. Hipótesis testables

1. **(H1)** En mercados laborales **concentrados** (alto $w'(L)$, poco poder de los
   trabajadores), un aumento moderado del salario mínimo **no reduce** —y puede aumentar— el
   empleo juvenil.
2. **(H2)** En mercados laborales **competitivos** ($w'(L)\to 0$), el mismo aumento **reduce**
   el empleo: $\partial L^*/\partial\bar w<0$.
3. **(H3)** El efecto del salario mínimo sobre el empleo es **decreciente** en el nivel del
   mínimo: monótonamente menos favorable conforme $\bar w$ sube (la "joroba").

## 7. Mapeo empírico

| Hipótesis | Estimando | Identificación | Dato necesario |
|---|---|---|---|
| H1 / H2 | $\Delta$ empleo juvenil ante cambio de $\bar w$, **interactuado** con concentración del mercado | **DiD** por región × tiempo; o **event study** alrededor de reformas del mínimo | Panel de empleo juvenil por región, fechas de reformas, índice de concentración (HHI) del empleador |
| H3 | Efecto marginal del nivel del mínimo (no lineal) | DiD con **dosis** (magnitud del incremento) | Variación en la magnitud de incrementos entre regiones/años |

*Estas hipótesis se pueden pasar a `Top_papers_creator` para el test empírico:* el pipeline
descubre datasets (p. ej. encuestas de hogares como la ENAHO en Perú), corre los pre-trends y
las pruebas de permutación, genera el código DiD, y escribe el paper.

## 8. Limitaciones y extensiones

El supuesto más frágil es **(A1)** monopsonio puro. La extensión natural es **oligopsonio**: con
$N$ firmas, el margen de monopsonio escala con $1/N$, y el rango en que el mínimo *ayuda* se
encoge conforme el mercado se vuelve competitivo. Esto convierte la forma de joroba en una
**predicción cuantitativa** ligada a la concentración medible del mercado.

---

> **Crítica de referee (una línea):** "Tu mecanismo entero descansa en $w'(L)>0$; si la oferta
> de trabajo juvenil es elástica, el modelo colapsa al caso competitivo — necesitas evidencia
> directa de poder de monopsonio, no solo asumirlo."
