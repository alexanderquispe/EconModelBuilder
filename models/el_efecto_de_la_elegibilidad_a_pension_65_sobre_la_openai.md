# Modelo (OpenAI gpt-5.5): El efecto de la elegibilidad a Pension 65 sobre la adopcion de billeteras digitales en adultos mayores

## 0. Intuición económica

La elegibilidad a Pensión 65 puede aumentar la adopción de billeteras digitales por dos canales simples:

1. **Canal ingreso/liquidez:** el adulto mayor recibe una transferencia $\tau$, lo que eleva su ingreso disponible y hace más rentable pagar el costo fijo de aprender/instalar/usar una billetera digital.
2. **Canal costo de adopción:** la interacción con el sistema de pagos —cuenta, agentes, capacitación, pagos recurrentes— puede reducir el costo fijo de adopción en $\delta$.

La predicción central es de umbral: algunos adultos mayores no adoptan porque el beneficio esperado no compensa el costo fijo; la elegibilidad puede empujarlos por encima del umbral.

---

## 1. Setup: agentes, variables de elección, parámetros

Considere un adulto mayor $i$ en un periodo.

### Variables exógenas

- $E_i \in \{0,1\}$: elegibilidad a Pensión 65.
- $\tau>0$: monto monetario de la pensión.
- $y_i>0$: ingreso no asociado a Pensión 65.
- $Y_i(E_i)=y_i+\tau E_i$: ingreso total.
- $p_i>0$: costo marginal de usar la billetera digital por unidad de transacción digital. Captura datos móviles, esfuerzo, comisiones, distancia a agentes, dificultad operativa.
- $\alpha_i>0$: valoración de los servicios digitales.
- $f_i(E_i)$: costo fijo de adopción de la billetera digital.

Suponga:

\[
f_i(E_i)=f_i^0-\delta E_i,
\]

donde:

- $f_i^0\geq 0$ es el costo fijo inicial de adopción.
- $\delta\geq 0$ mide cuánto reduce la elegibilidad el costo fijo de adoptar, por ejemplo vía bancarización, capacitación, acompañamiento o pagos recurrentes.

Para generar predicciones probabilísticas, permita heterogeneidad en costos fijos:

\[
f_i^0=\bar f+\nu_i,
\]

donde $\nu_i$ tiene distribución continua $H(\nu)$ y densidad $h(\nu)>0$ cerca del margen de adopción.

### Variables de elección

El adulto elige:

- $A_i\in\{0,1\}$: adopta billetera digital.
- $x_i\geq 0$: intensidad de uso de la billetera si adopta.
- $c_i>0$: consumo del bien numeraire.

---

## 2. Supuestos

**A1. Racionalidad estática.** El adulto mayor maximiza utilidad de un periodo.

**A2. Preferencias simples.** Si adopta, obtiene utilidad:

\[
u(c,x)=\ln c+\alpha \ln(1+x).
\]

Si no adopta, $x=0$ y consume todo su ingreso.

**A3. Tecnología de adopción.** Adoptar exige pagar un costo fijo monetario/equivalente $f(E)$ y un costo marginal $p$ por unidad de uso digital.

**A4. Elegibilidad como shock de recursos/costos.** La elegibilidad solo afecta al individuo mediante $\tau$ y $\delta$:

\[
Y(E)=y+\tau E,\qquad f(E)=f^0-\delta E.
\]

Este es un supuesto fuerte.

**A5. Interioridad para las derivadas principales.** Cuando adopta, se analiza el caso interior:

\[
\alpha\big(Y-f\big)>p.
\]

Si esta condición falla, el uso óptimo de la billetera es cero.

**A6. Costos fijos no negativos.**

\[
f(E)\geq 0.
\]

**A7. Heterogeneidad continua.** $\nu_i$ tiene densidad positiva cerca del umbral de adopción.

**A8. Supuesto empírico local.** En torno al umbral de edad de 65 años, los resultados potenciales de adopción habrían evolucionado suavemente en ausencia de Pensión 65.

Este supuesto es heroico y será el más atacable en una estrategia RDD.

---

## 3. El problema: función objetivo

Defina:

\[
Y=y+\tau E,
\qquad
f=f^0-\delta E,
\qquad
Z=Y-f.
\]

### No adoptar

Si el individuo no adopta:

\[
A=0,\qquad x=0,\qquad c=Y.
\]

Su utilidad indirecta es:

\[
V_0(Y)=\ln Y.
\]

### Adoptar

Si adopta, paga $f$ y elige $x\geq 0$:

\[
\max_{x\geq 0}\; \ln c+\alpha\ln(1+x)
\]

sujeto a:

\[
c+p x+f=Y.
\]

Sustituyendo $c=Y-f-px=Z-px$:

\[
V_1(Y,f,p,\alpha)=\max_{x\geq 0}\left\{\ln(Z-px)+\alpha\ln(1+x)\right\}.
\]

La regla de adopción es:

\[
A^*=1\{V_1(Y,f,p,\alpha)\geq V_0(Y)\}.
\]

---

## 4. Solución: condiciones de primer orden

El problema interior de uso digital es:

\[
\max_x\; \ell(x)=\ln(Z-px)+\alpha\ln(1+x).
\]

### Primera derivada

\[
\frac{\partial \ell}{\partial x}
=
\frac{\partial}{\partial x}\ln(Z-px)
+
\frac{\partial}{\partial x}\alpha\ln(1+x).
\]

Como:

\[
\frac{\partial}{\partial x}\ln(Z-px)
=
-\frac{p}{Z-px},
\]

y:

\[
\frac{\partial}{\partial x}\alpha\ln(1+x)
=
\frac{\alpha}{1+x},
\]

la condición de primer orden es:

\[
-\frac{p}{Z-px}+\frac{\alpha}{1+x}=0.
\]

Por tanto:

\[
\frac{\alpha}{1+x}=\frac{p}{Z-px}.
\]

Multiplicando en cruz:

\[
\alpha(Z-px)=p(1+x).
\]

Expandiendo:

\[
\alpha Z-\alpha p x=p+p x.
\]

Reordenando:

\[
\alpha Z-p=p x(1+\alpha).
\]

Luego:

\[
x^*=\frac{\alpha Z-p}{p(1+\alpha)}.
\]

Sustituyendo $Z=Y-f$:

\[
x^*=\frac{\alpha(Y-f)-p}{p(1+\alpha)}.
\]

Esta solución es interior si:

\[
x^*>0
\iff
\alpha(Y-f)>p.
\]

### Segunda derivada

\[
\frac{\partial^2 \ell}{\partial x^2}
=
-\frac{p^2}{(Z-px)^2}
-
\frac{\alpha}{(1+x)^2}
<0.
\]

Por tanto, la solución interior es única y global.

### Consumo óptimo

Como:

\[
c^*=Z-px^*,
\]

tenemos:

\[
p x^*=\frac{\alpha Z-p}{1+\alpha}.
\]

Entonces:

\[
c^*
=
Z-\frac{\alpha Z-p}{1+\alpha}
=
\frac{(1+\alpha)Z-\alpha Z+p}{1+\alpha}
=
\frac{Z+p}{1+\alpha}.
\]

Además:

\[
1+x^*
=
1+\frac{\alpha Z-p}{p(1+\alpha)}
=
\frac{p(1+\alpha)+\alpha Z-p}{p(1+\alpha)}
=
\frac{\alpha(Z+p)}{p(1+\alpha)}.
\]

### Utilidad indirecta si adopta

\[
V_1
=
\ln c^*+\alpha\ln(1+x^*).
\]

Sustituyendo:

\[
V_1
=
\ln\left(\frac{Z+p}{1+\alpha}\right)
+
\alpha
\ln\left(\frac{\alpha(Z+p)}{p(1+\alpha)}\right).
\]

Expandiendo:

\[
V_1
=
(1+\alpha)\ln(Z+p)
+
\alpha\ln\alpha
-
\alpha\ln p
-
(1+\alpha)\ln(1+\alpha).
\]

Como $Z=Y-f$:

\[
V_1(Y,f,p,\alpha)
=
(1+\alpha)\ln(Y-f+p)
+
\alpha\ln\alpha
-
\alpha\ln p
-
(1+\alpha)\ln(1+\alpha).
\]

### Ganancia neta de adoptar

Defina:

\[
G(Y,f,p,\alpha)=V_1(Y,f,p,\alpha)-V_0(Y).
\]

Entonces:

\[
G
=
(1+\alpha)\ln(Y-f+p)
+
\alpha\ln\alpha
-
\alpha\ln p
-
(1+\alpha)\ln(1+\alpha)
-
\ln Y.
\]

El individuo adopta si:

\[
G(Y,f,p,\alpha)\geq 0
\]

y además:

\[
\alpha(Y-f)>p.
\]

Equivalente:

\[
\frac{\alpha^\alpha (Y-f+p)^{1+\alpha}}
{p^\alpha(1+\alpha)^{1+\alpha}Y}
\geq 1.
\]

---

## 5. Estática comparativa

Todas las derivadas siguientes se evalúan en la región interior:

\[
\alpha(Y-f)>p.
\]

### Derivadas del uso óptimo $x^*$

Recordemos:

\[
x^*=\frac{\alpha(Y-f)-p}{p(1+\alpha)}.
\]

#### Con respecto al ingreso

\[
\frac{\partial x^*}{\partial Y}
=
\frac{\alpha}{p(1+\alpha)}
>0.
\]

El ingreso aumenta el uso de billetera.

#### Con respecto al costo fijo

\[
\frac{\partial x^*}{\partial f}
=
-\frac{\alpha}{p(1+\alpha)}
<0.
\]

Un mayor costo fijo reduce el uso condicional a adoptar.

#### Con respecto a la elegibilidad

Como:

\[
Y(E)=y+\tau E,
\qquad
f(E)=f^0-\delta E,
\]

tenemos:

\[
\frac{dY}{dE}=\tau,
\qquad
\frac{df}{dE}=-\delta.
\]

Por regla de la cadena:

\[
\frac{d x^*}{dE}
=
\frac{\partial x^*}{\partial Y}\frac{dY}{dE}
+
\frac{\partial x^*}{\partial f}\frac{df}{dE}.
\]

Sustituyendo:

\[
\frac{d x^*}{dE}
=
\frac{\alpha}{p(1+\alpha)}\tau
+
\left(-\frac{\alpha}{p(1+\alpha)}\right)(-\delta).
\]

Por tanto:

\[
\frac{d x^*}{dE}
=
\frac{\alpha(\tau+\delta)}{p(1+\alpha)}
>0,
\]

si $\tau+\delta>0$.

#### Con respecto al costo marginal digital

\[
x^*
=
\frac{\alpha(Y-f)}{p(1+\alpha)}
-
\frac{1}{1+\alpha}.
\]

Entonces:

\[
\frac{\partial x^*}{\partial p}
=
-\frac{\alpha(Y-f)}{p^2(1+\alpha)}
<0.
\]

#### Con respecto a la valoración digital

\[
\frac{\partial x^*}{\partial \alpha}
=
\frac{Y-f+p}{p(1+\alpha)^2}
>0.
\]

#### Interacción elegibilidad-costo marginal

\[
\frac{\partial^2 x^*}{\partial E\,\partial p}
=
-\frac{\alpha(\tau+\delta)}{p^2(1+\alpha)}
<0.
\]

La elegibilidad aumenta más el uso digital cuando el costo marginal $p$ es bajo.

---

### Derivadas de la ganancia de adoptar $G$

Recordemos:

\[
G
=
(1+\alpha)\ln(Y-f+p)
+
\alpha\ln\alpha
-
\alpha\ln p
-
(1+\alpha)\ln(1+\alpha)
-
\ln Y.
\]

#### Derivada respecto al ingreso

\[
\frac{\partial G}{\partial Y}
=
\frac{1+\alpha}{Y-f+p}
-
\frac{1}{Y}.
\]

Llevando a común denominador:

\[
\frac{\partial G}{\partial Y}
=
\frac{(1+\alpha)Y-(Y-f+p)}
{Y(Y-f+p)}.
\]

Simplificando:

\[
\frac{\partial G}{\partial Y}
=
\frac{\alpha Y+f-p}
{Y(Y-f+p)}.
\]

Bajo interioridad:

\[
\alpha(Y-f)>p.
\]

Esto implica:

\[
\alpha Y>p+\alpha f.
\]

Entonces:

\[
\alpha Y+f-p>(1+\alpha)f\geq 0.
\]

Por tanto:

\[
\frac{\partial G}{\partial Y}>0.
\]

#### Derivada respecto al costo fijo

\[
\frac{\partial G}{\partial f}
=
-\frac{1+\alpha}{Y-f+p}
<0.
\]

#### Derivada respecto al costo marginal

\[
\frac{\partial G}{\partial p}
=
\frac{1+\alpha}{Y-f+p}
-
\frac{\alpha}{p}.
\]

Llevando a común denominador:

\[
\frac{\partial G}{\partial p}
=
\frac{p(1+\alpha)-\alpha(Y-f+p)}
{p(Y-f+p)}.
\]

Simplificando:

\[
\frac{\partial G}{\partial p}
=
\frac{p-\alpha(Y-f)}
{p(Y-f+p)}.
\]

Bajo interioridad $\alpha(Y-f)>p$:

\[
\frac{\partial G}{\partial p}<0.
\]

#### Derivada total respecto a elegibilidad

\[
\frac{dG}{dE}
=
\frac{\partial G}{\partial Y}\tau
+
\frac{\partial G}{\partial f}(-\delta).
\]

Sustituyendo:

\[
\frac{dG}{dE}
=
\tau
\frac{\alpha Y+f-p}{Y(Y-f+p)}
+
\delta
\frac{1+\alpha}{Y-f+p}.
\]

Por tanto:

\[
\frac{dG}{dE}>0,
\]

si $\tau\geq 0$, $\delta\geq 0$, al menos uno estrictamente positivo, y se cumple interioridad.

#### Interacción elegibilidad-costo marginal en la ganancia de adoptar

Defina:

\[
G_E
=
\frac{dG}{dE}.
\]

Entonces:

\[
G_E
=
\tau
\frac{\alpha Y+f-p}{Y(Y-f+p)}
+
\delta
\frac{1+\alpha}{Y-f+p}.
\]

Derivando respecto a $p$:

\[
\frac{\partial G_E}{\partial p}
=
-\frac{(1+\alpha)(\tau+\delta)}
{(Y-f+p)^2}
<0.
\]

La ganancia inducida por Pensión 65 es mayor cuando usar billeteras digitales es menos costoso.

---

### Probabilidad agregada de adopción

Sea:

\[
f_i^0=\bar f+\nu_i.
\]

El individuo adopta si:

\[
G(y+\tau E,\bar f+\nu_i-\delta E,p,\alpha)\geq 0.
\]

Defina el umbral $\nu^*(E)$ tal que:

\[
G(y+\tau E,\bar f+\nu^*(E)-\delta E,p,\alpha)=0.
\]

Entonces:

\[
P(A=1\mid E)=H(\nu^*(E)).
\]

Diferenciando implícitamente:

\[
0
=
G_Y\tau
+
G_f\left(\frac{d\nu^*}{dE}-\delta\right).
\]

Por tanto:

\[
G_f\frac{d\nu^*}{dE}
=
-G_Y\tau+G_f\delta.
\]

Luego:

\[
\frac{d\nu^*}{dE}
=
\delta
-
\tau\frac{G_Y}{G_f}.
\]

Como:

\[
G_Y=
\frac{\alpha Y+f-p}{Y(Y-f+p)},
\]

y:

\[
G_f=
-\frac{1+\alpha}{Y-f+p},
\]

se obtiene:

\[
\frac{d\nu^*}{dE}
=
\delta
+
\tau
\frac{\alpha Y+f-p}{(1+\alpha)Y}.
\]

Bajo interioridad:

\[
\frac{d\nu^*}{dE}>0.
\]

Finalmente:

\[
\frac{dP(A=1\mid E)}{dE}
=
h(\nu^*)\frac{d\nu^*}{dE}.
\]

Entonces:

\[
\frac{dP(A=1\mid E)}{dE}
=
h(\nu^*)
\left[
\delta
+
\tau
\frac{\alpha Y+f-p}{(1+\alpha)Y}
\right]
>0.
\]

---

### Tabla resumen

| Objeto | Derivada | Signo | Supuesto que garantiza el signo |
|---|---:|---:|---|
| Uso digital | $\frac{\partial x^*}{\partial Y}=\frac{\alpha}{p(1+\alpha)}$ | $+$ | $\alpha,p>0$ |
| Uso digital | $\frac{\partial x^*}{\partial f}=-\frac{\alpha}{p(1+\alpha)}$ | $-$ | $\alpha,p>0$ |
| Uso digital | $\frac{d x^*}{dE}=\frac{\alpha(\tau+\delta)}{p(1+\alpha)}$ | $+$ | $\tau+\delta>0$ |
| Uso digital | $\frac{\partial x^*}{\partial p}=-\frac{\alpha(Y-f)}{p^2(1+\alpha)}$ | $-$ | $Y>f$ |
| Uso digital | $\frac{\partial x^*}{\partial \alpha}=\frac{Y-f+p}{p(1+\alpha)^2}$ | $+$ | $Y>f$, $p>0$ |
| Ganancia adopción | $\frac{\partial G}{\partial Y}=\frac{\alpha Y+f-p}{Y(Y-f+p)}$ | $+$ | Interioridad $\alpha(Y-f)>p$, $f\geq 0$ |
| Ganancia adopción | $\frac{\partial G}{\partial f}=-\frac{1+\alpha}{Y-f+p}$ | $-$ | $Y-f+p>0$ |
| Ganancia adopción | $\frac{\partial G}{\partial p}=\frac{p-\alpha(Y-f)}{p(Y-f+p)}$ | $-$ | Interioridad |
| Ganancia adopción | $\frac{dG}{dE}=\tau\frac{\alpha Y+f-p}{Y(Y-f+p)}+\delta\frac{1+\alpha}{Y-f+p}$ | $+$ | $\tau,\delta\geq 0$, interioridad |
| Probabilidad adopción | $\frac{dP}{dE}=h(\nu^*)\left[\delta+\tau\frac{\alpha Y+f-p}{(1+\alpha)Y}\right]$ | $+$ | $h(\nu^*)>0$, interioridad |
| Complementariedad digital | $\frac{\partial^2 x^*}{\partial E\partial p}=-\frac{\alpha(\tau+\delta)}{p^2(1+\alpha)}$ | $-$ | $\tau+\delta>0$ |
| Complementariedad digital | $\frac{\partial G_E}{\partial p}=-\frac{(1+\alpha)(\tau+\delta)}{(Y-f+p)^2}$ | $-$ | $\tau+\delta>0$ |

---

## 6. Hipótesis testables

### H1. Elegibilidad aumenta la probabilidad de adoptar billetera digital

Predicción:

\[
\frac{dP(A=1\mid E)}{dE}>0.
\]

Magnitud local aproximada:

\[
\Delta P(A=1)
\approx
h(\nu^*)
\left[
\delta
+
\tau
\frac{\alpha Y+f-p}{(1+\alpha)Y}
\right].
\]

**Hipótesis falsable:**

\[
H_1:\quad \beta_A>0,
\]

donde $\beta_A$ es el efecto de la elegibilidad a Pensión 65 sobre un indicador de adopción de billetera digital.

---

### H2. Elegibilidad aumenta la intensidad de uso entre adoptantes marginales o siempre adoptantes

Predicción estructural:

\[
\frac{d x^*}{dE}
=
\frac{\alpha(\tau+\delta)}{p(1+\alpha)}
>0.
\]

**Hipótesis falsable:**

\[
H_2:\quad \beta_X>0,
\]

donde $\beta_X$ es el efecto de elegibilidad sobre número de transacciones, valor transado o uso mensual de billetera digital.

---

### H3. El efecto es mayor donde el costo digital $p$ es menor

La predicción es:

\[
\frac{\partial^2 x^*}{\partial E\partial p}<0.
\]

También:

\[
\frac{\partial G_E}{\partial p}<0.
\]

Por tanto, el efecto de Pensión 65 debe ser mayor para adultos mayores con:

- teléfono inteligente previo,
- cobertura 4G/5G,
- menor distancia a agentes financieros,
- mayor alfabetización digital,
- presencia de comercios que aceptan pagos digitales.

**Hipótesis falsable:**

\[
H_3:\quad \beta_{E\times LowCost}>0.
\]

Equivalente, si se mide directamente $p$:

\[
H_3':\quad \beta_{E\times p}<0.
\]

---

### H4. No debe haber salto en adopción a los 65 años entre adultos no elegibles por pobreza

Si un adulto no cumple los criterios socioeconómicos de Pensión 65, cruzar 65 años no cambia $E$.

Predicción:

\[
\Delta_{65}^{NoElegibles}=0.
\]

**Hipótesis falsable de placebo:**

\[
H_4:\quad \beta_{65}^{NoElegibles}=0.
\]

Un salto positivo en este grupo sugeriría que el diseño RDD confunde Pensión 65 con otros cambios a los 65 años.

---

### H5. El efecto debe aparecer después de la afiliación o primer pago, no antes

Si la adopción responde a la transferencia o a la reducción de costos de adopción, no debe observarse aumento antes de la fecha de elegibilidad/enrolamiento.

Predicción de event study:

\[
\beta_k=0\quad \text{para } k<0,
\]

y:

\[
\beta_k>0\quad \text{para } k\geq 0.
\]

---

### H6. Intervenciones que reduzcan costos de adopción amplifican el efecto

Como:

\[
\frac{dP}{dE}
=
h(\nu^*)
\left[
\delta
+
\tau
\frac{\alpha Y+f-p}{(1+\alpha)Y}
\right],
\]

entonces:

\[
\frac{\partial}{\partial \delta}\left(\frac{dP}{dE}\right)
=
h(\nu^*)>0.
\]

**Hipótesis falsable:**

\[
H_6:\quad \beta_{E\times Training}>0.
\]

El efecto de Pensión 65 debe ser mayor en zonas con campañas de alfabetización financiera, pagos digitales asistidos o reducción de costos de enrolamiento.

---

## 7. Mapeo empírico

| Hipótesis | Estimando | Estrategia de identificación | Datos necesarios |
|---|---|---|---|
| H1: elegibilidad aumenta adopción | RDD ITT: $\tau_{ITT}^{RD}=\lim_{a\downarrow65}E[A_i\mid age_i=a,S_i=1]-\lim_{a\uparrow65}E[A_i\mid age_i=a,S_i=1]$ | **RDD por edad 65** entre adultos que cumplen condición SISFOH/pobreza. Running variable: edad en meses. Tratamiento: elegibilidad. | RENIEC para edad; SISFOH/MIDIS para clasificación socioeconómica; padrón Pensión 65; variable de adopción de billetera digital de registros administrativos de Yape, Plin, BIM, Tunki, Banco de la Nación, SBS/BCRP, o encuestas como ENAHO si mide billeteras/banca móvil. |
| H1, efecto de recibir Pensión 65 | Fuzzy RDD / IV: $\tau_{LATE}^{FRD}=\frac{\Delta A}{\Delta D}$, donde $D_i$ es recibir Pensión 65 | **Fuzzy RDD**: edad $\geq 65$ e inclusión SISFOH instrumentan recepción efectiva. Requiere primera etapa fuerte. | Padrón de usuarios Pensión 65 con fecha de afiliación y pagos; datos de adopción digital; edad exacta; clasificación SISFOH. |
| H2: elegibilidad aumenta uso | $\tau_X^{RD}=\lim_{a\downarrow65}E[X_i\mid a,S_i=1]-\lim_{a\uparrow65}E[X_i\mid a,S_i=1]$ | **RDD** sobre número o monto de transacciones digitales. También IV si se estima efecto de recibir Pensión 65. | Datos transaccionales mensuales de proveedores de billeteras o del sistema financiero; identificación individual vía DNI; fecha de elegibilidad/enrolamiento. |
| H3: efecto mayor con bajo costo digital | Coeficiente de interacción $\beta_3$ en $A_i=\beta_1E_i+\beta_2LowCost_i+\beta_3(E_i\times LowCost_i)+g(age_i-65)+\varepsilon_i$ | **RDD con heterogeneidad** o triple diferencia. $LowCost_i$ debe ser predeterminado: cobertura móvil previa, smartphone previo, distancia a agente antes de elegibilidad. | OSIPTEL/MTC para cobertura 3G/4G/5G; ENAHO/TIC para tenencia de celular e internet; geolocalización de agentes corresponsales; SBS/Banco de la Nación para puntos de atención. |
| H4: placebo en no elegibles | $\Delta_{65}^{NoElegibles}$ | **RDD placebo** entre adultos no pobres/no SISFOH elegibles. Debe ser cero. | Misma base que H1, pero restringiendo a no elegibles socioeconómicamente. |
| H5: dinámica temporal | Event study: $A_{it}=\sum_{k\neq -1}\beta_k1[t-t_i^*=k]+\mu_i+\lambda_t+\varepsilon_{it}$ | **Event study** alrededor de fecha de afiliación o primer pago. Validación: $\beta_k=0$ antes del evento. | Panel individuo-mes con fecha de enrolamiento Pensión 65 y fecha de apertura/uso de billetera digital. |
| H6: reducción de costos amplifica efecto | $\beta$ en DiD o triple diferencia: $A_{idt}=\beta(E_i\times Campaign_{dt})+\mu_i+\lambda_t+\gamma_d t+\varepsilon_{idt}$ | **DiD / triple diferencia** usando campañas de alfabetización financiera, digitalización de pagos o asistencia tecnológica desplegadas escalonadamente por distrito. | Fechas y distritos de campañas MIDIS/Banco de la Nación/SBS; padrón Pensión 65; datos de billeteras; controles distritales. |

### Especificación RDD principal

Para adultos cercanos a 65 años y elegibles socioeconómicamente:

\[
A_i
=
\beta_0
+
\beta_1 \mathbf{1}\{age_i\geq 65\}
+
g_-(age_i-65)\mathbf{1}\{age_i<65\}
+
g_+(age_i-65)\mathbf{1}\{age_i\geq 65\}
+
X_i'\gamma
+
\varepsilon_i.
\]

La predicción del modelo es:

\[
\beta_1>0.
\]

Si la recepción efectiva de Pensión 65 es imperfecta:

Primera etapa:

\[
D_i
=
\pi_0
+
\pi_1 \mathbf{1}\{age_i\geq 65\}
+
g(age_i-65)
+
X_i'\rho
+
u_i.
\]

Segunda etapa:

\[
A_i
=
\beta_0
+
\beta_1 \widehat D_i
+
g(age_i-65)
+
X_i'\gamma
+
\varepsilon_i.
\]

La predicción es:

\[
\beta_1>0.
\]

### Supuestos de identificación por diseño

Para RDD:

1. No manipulación de edad.
2. Continuidad de resultados potenciales en 65 años.
3. No otros programas o shocks que cambien discontinuamente exactamente a los 65 años y afecten billeteras digitales.
4. Balance de covariables alrededor del umbral.
5. Primera etapa fuerte si se usa fuzzy RDD.

Para IV:

1. Relevancia: elegibilidad aumenta recepción de Pensión 65.
2. Exclusión: elegibilidad afecta adopción solo por Pensión 65.
3. Monotonicidad: no hay individuos que pierdan recepción por volverse elegibles.

Para event study:

1. No anticipación.
2. Tendencias paralelas entre tratados y controles aún no tratados.
3. Correcto tratamiento de adopción escalonada, por ejemplo con estimadores tipo Callaway-Sant’Anna o Sun-Abraham.

---

## 8. Limitaciones y extensiones

1. **El modelo supone efecto positivo por ingreso.** Si Pensión 65 se paga principalmente en efectivo y refuerza hábitos de efectivo, el efecto podría ser nulo o incluso negativo.

2. **No modela hogares.** En la práctica, hijos o cuidadores podrían manejar la billetera digital del adulto mayor.

3. **No incorpora redes.** La utilidad de billeteras digitales depende de que comercios, familiares y vecinos también las usen.

4. **No distingue adopción de uso real.** Abrir una billetera no implica usarla activamente.

5. **El RDD en edad 65 puede estar contaminado.** Otros cambios a los 65 años —salud, retiro laboral, beneficios sociales— pueden afectar adopción digital.

6. **La elegibilidad no equivale a recepción.** Si hay fricciones administrativas, el estimando ITT de elegibilidad puede ser menor que el efecto de recibir efectivamente Pensión 65.

7. **Extensión natural:** modelo dinámico donde adoptar hoy reduce costos de uso futuro mediante aprendizaje.

8. **Otra extensión:** incorporar restricciones de smartphone. Si no hay teléfono inteligente, puede modelarse como $p\to \infty$ o $f\to \infty$, lo que predice efecto nulo de Pensión 65 en ese subgrupo.

*Crítica de referee: el supuesto más vulnerable es que cruzar los 65 años afecta la adopción digital solo mediante Pensión 65 y no por otros cambios discontinuos asociados a edad, salud, retiro o programas sociales.*
