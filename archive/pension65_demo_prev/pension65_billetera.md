# Modelo: elegibilidad a Pensión 65 y adopción de billeteras digitales

## 0. Intuición económica
Recibir una transferencia estatal a través de un canal digital eleva el **retorno** de usar una
billetera (acceso a cash-in/out, hábito, una cuenta ya abierta). Al cruzar los 65 años, el adulto
mayor pobre se vuelve elegible a Pensión 65, su retorno al pago digital salta, y los que estaban
**cerca del margen de adopción** adoptan. El tamaño del salto depende de cuánto sube el retorno, de
la **toma del programa** (diseño *fuzzy*) y de la densidad de adoptantes marginales.

## 1. Setup
- **Agentes:** un continuo de adultos mayores, heterogéneos en el **costo fijo de adopción**
  $F \sim G$, con densidad $g>0$ en $[0,\bar F]$.
- **Variable de elección:** intensidad de uso de pagos digitales $x \ge 0$ (y la decisión de adoptar,
  $x>0$, que cuesta $F$).
- **Parámetros:** $\theta$ = retorno del pago digital; $p>0$ = costo por transacción; $v(\cdot)$ con
  $v'>0$, $v''<0$, $v(0)=0$ (beneficio cóncavo del uso).

## 2. Supuestos
1. **(A1)** $v$ es estrictamente cóncava y creciente: $v'>0$, $v''<0$. *(Rendimientos decrecientes del uso.)*
2. **(A2)** El retorno depende de la elegibilidad $a\in\{0,1\}$: $\theta(a)=\theta_0+\delta\,a$, con $\delta>0$. Recibir Pensión 65 por canal digital sube el retorno.
3. **(A3)** Elegibilidad **fuzzy**: a los 65 años, $a$ salta de 0 a 1 solo para los *compliers* (pobres que se enrolan); la tasa de toma es $\tau\in(0,1]$.

## 3. Problema
Cada agente maximiza
$$\max_{x\ge 0}\; U(x) = \theta\,v(x) - p\,x - F\,\mathbf{1}\{x>0\}.$$

## 4. Solución: FOC y SOC

**Margen intensivo (interior, $x>0$).** La condición de primer orden es
$$\frac{\partial U}{\partial x} = \theta\,v'(x^\*) - p = 0 \quad\Longrightarrow\quad v'(x^\*)=\frac{p}{\theta}.$$
La **condición de segundo orden** se cumple:
$$\frac{\partial^2 U}{\partial x^2} = \theta\,v''(x^\*) < 0 \quad\text{(por A1)},$$
de modo que $x^\*(\theta)$ es un **máximo interior único** (objetivo estrictamente cóncavo ⇒ existencia
y unicidad de la solución interior cuando $\theta v'(0)>p$; si no, $x^\*=0$).

**Margen extensivo (adoptar o no).** Sea el excedente bruto indirecto
$s(\theta) \equiv \theta\,v(x^\*(\theta)) - p\,x^\*(\theta)$. El agente **adopta** si
$s(\theta) \ge F$. La **tasa de adopción** poblacional es
$$A(\theta) = \Pr(F \le s(\theta)) = G\big(s(\theta)\big).$$

## 5. Estática comparativa

**Uso.** Diferenciando la FOC $\theta v'(x^\*)=p$ respecto de $\theta$:
$$v'(x^\*) + \theta\,v''(x^\*)\frac{\partial x^\*}{\partial \theta} = 0
\quad\Longrightarrow\quad
\frac{\partial x^\*}{\partial \theta} = -\frac{v'(x^\*)}{\theta\,v''(x^\*)} > 0.$$
El uso crece con el retorno.

**Excedente.** Por el **teorema de la envolvente**, $s'(\theta) = v(x^\*(\theta)) > 0$ (el ajuste de
$x^\*$ no aporta a primer orden). El excedente crece con $\theta$.

**Adopción.** Por la regla de la cadena,
$$\frac{\partial A}{\partial \theta} = g\big(s(\theta)\big)\,s'(\theta) = g\big(s(\theta)\big)\,v(x^\*(\theta)) > 0.$$

| Parámetro | Efecto sobre la adopción $A$ | Signo | Supuesto |
|---|---|---|---|
| Retorno $\theta$ | $g(s)\,v(x^\*)$ | $>0$ | A1 |
| Shock de elegibilidad $\delta$ | $A(\theta_0+\delta)-A(\theta_0)$ | $>0$ | A2 |
| Toma del programa $\tau$ | escala el salto observado | $>0$ | A3 |

**El salto en el RDD.** Al cruzar 65, el retorno salta $\theta_0\to\theta_0+\delta$ para los compliers.
El efecto de **intención de tratar** (reduced form) sobre la adopción es
$$\Delta_{ITT} = \tau\,\big[\,G(s(\theta_0+\delta)) - G(s(\theta_0))\,\big] \ge 0,$$
y el efecto local sobre los compliers (LATE *fuzzy*) es $\Delta_{ITT}/\tau$.

## 6. Hipótesis testables
1. **(H1)** Cruzar los 65 **aumenta** la adopción de billetera: $\Delta_{ITT}\ge 0$, y $>0$ si $\delta,\tau>0$ y hay densidad de adoptantes marginales.
2. **(H2)** El efecto se **concentra en los pobres** (los elegibles reales): donde la densidad de adoptantes marginales $g(s)$ es mayor —baja adopción de base— el salto es mayor.
3. **(H3)** Diseño **fuzzy**: el estimador *sharp* subestima el efecto sobre compliers por el factor $\tau<1$; el LATE = reduced form / primera etapa.

## 7. Mapeo empírico

| Hipótesis | Estimando | Identificación | Dato |
|---|---|---|---|
| H1 | Salto en $A$ en edad=65 | **RDD** (lineal local, ventana en torno a 65) | ENAHO 2024: EDAD, TIENE_BILLETERA |
| H2 | Salto por subgrupo de pobreza | RDD por submuestra SISFOH | + POBREZA |
| H3 | LATE = RF / toma | RDD fuzzy (IV con $a$ instrumentada por $\ge 65$) | + registro de enrolamiento |

## 8. Ejemplo paramétrico
Sea $v(x)=\ln(1+x)$. La FOC da $x^\*=\theta/p-1$ (si $\theta>p$, si no $x^\*=0$), y
$s(\theta)=\theta\ln(\theta/p)-\theta+p$, con $s'(\theta)=\ln(\theta/p)>0$. Con $G$ uniforme en
$[0,\bar F]$, $A(\theta)=s(\theta)/\bar F$ y el salto es $[\,s(\theta_0+\delta)-s(\theta_0)\,]\tau/\bar F$,
creciente en $\delta$ y $\tau$.

## 9. Limitaciones y extensiones
El supuesto más frágil no es del modelo sino de su **identificación empírica**: en una sección cruzada
la edad confunde **efecto de programa** con **efecto de cohorte** (los nacidos antes tienen menor
familiaridad digital). El RDD lo mitiga solo si el gradiente de cohorte es **continuo en 65**; con
varias olas, un DiD por cohorte separaría ambos efectos.

---

> **Auto-verificación:** revisados los signos —$\partial x^\*/\partial\theta>0$ (de la FOC, con
> $v''<0$), $s'(\theta)=v(x^\*)>0$ (envolvente), $\partial A/\partial\theta>0$ (cadena)—; SOC
> $\theta v''<0$ confirmada; ningún supuesto oculto (A1–A3 sostienen cada paso). Para un segundo pase
> independiente: `build_model_openai.py "..." --model gpt-5.5-pro`.
>
> **Crítica de referee (una línea):** "El umbral de 65 es *necesario pero no suficiente* (Pensión 65
> exige pobreza), así que el diseño es fuzzy y, peor, la sección cruzada no separa programa de cohorte
> — necesitas la primera etapa de enrolamiento y, idealmente, varias olas."
