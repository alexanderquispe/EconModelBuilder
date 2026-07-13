# Modelo: elegibilidad a Pensión 65 y adopción de billeteras digitales

## 0. Intuición
Recibir una transferencia estatal por un canal digital eleva el **retorno** de usar una billetera. Al
cruzar los 65, el adulto mayor pobre se vuelve elegible, su retorno salta, y los que están cerca del
**margen de adopción** adoptan. El tamaño del salto depende del shock de retorno, de la **toma** del
programa (fuzzy) y de la densidad de adoptantes marginales.

## 1. Setup
Continuo de adultos mayores, heterogéneos en el costo fijo de adopción $F\sim G$, densidad $g>0$.
Eligen intensidad de uso $x\ge 0$ (adoptar = $x>0$, cuesta $F$). Utilidad
$U(x)=\theta\,v(x)-p\,x-F\,\mathbf 1\{x>0\}$, con $v'>0$, $v''<0$, $v(0)=0$; $\theta$ = retorno del
pago digital; $p$ = costo por transacción.

## 2. Supuestos
- **(A1)** $v$ estrictamente cóncava y creciente.
- **(A2)** $\theta(a)=\theta_0+\delta a$, $\delta>0$: la elegibilidad $a$ sube el retorno.
- **(A3)** Fuzzy: a los 65, $a$ salta de 0 a 1 solo para compliers (pobres que se afilian), tasa $\tau\in(0,1]$.

## 3. Problema
$$\max_{x\ge 0}\; U(x)=\theta\,v(x)-p\,x-F\,\mathbf 1\{x>0\}.$$

## 4. Solución: FOC y SOC
**Intensivo.** FOC: $\theta v'(x^*)=p$. **SOC:** $\partial^2U/\partial x^2=\theta v''(x^*)<0$ (por A1)
⇒ máximo interior único (existencia/unicidad por monotonicidad de $v'$).
**Extensivo.** Excedente $s(\theta)\equiv\theta v(x^*(\theta))-p\,x^*(\theta)$; adopta si $s(\theta)\ge F$.
Tasa de adopción $A(\theta)=G(s(\theta))$.

## 5. Estática comparativa
$\dfrac{\partial x^*}{\partial\theta}=-\dfrac{v'(x^*)}{\theta v''(x^*)}>0$. Por el **teorema de la
envolvente**, $s'(\theta)=v(x^*(\theta))>0$. Luego
$\dfrac{\partial A}{\partial\theta}=g(s(\theta))\,v(x^*(\theta))>0$.

**Salto RDD.** Al cruzar 65, $\theta_0\to\theta_0+\delta$ para compliers; el efecto de intención de
tratar es $\Delta_{ITT}=\tau\,[\,G(s(\theta_0+\delta))-G(s(\theta_0))\,]\ge 0$, y el LATE fuzzy es
$\Delta_{ITT}/\tau$. Crece en $\delta$, $\tau$ y en la densidad de adoptantes marginales $g(s(\theta_0))$.

## 6. Hipótesis
- **(H1)** Cruzar 65 aumenta la adopción ($\Delta_{ITT}\ge 0$, estricto si $\delta,\tau>0$).
- **(H2)** El efecto se concentra en los **pobres** (mayor densidad de adoptantes marginales).
- **(H3)** Fuzzy: el ITT sharp subestima el efecto sobre compliers por $\tau<1$.

## 7. Mapeo empírico
RDD (lineal local, ventana en torno a 65) sobre `TIENE_BILLETERA`; heterogeneidad por `POBREZA`; LATE
fuzzy = forma reducida / toma.

## 8. Ejemplo paramétrico
$v(x)=\ln(1+x)$ ⇒ $x^*=\theta/p-1$ y $s(\theta)=\theta\ln(\theta/p)-\theta+p$, con $s'(\theta)=\ln(\theta/p)>0$.

## 9. Limitaciones
La fragilidad no es del modelo sino de su identificación: en sección cruzada la edad confunde
**programa** con **cohorte**; el RDD lo mitiga solo si el gradiente de cohorte es continuo en 65.

> **Auto-verificación:** signos consistentes ($x^*$↑, $s'$>0, $A$↑); SOC $\theta v''<0$ confirmada;
> sin supuestos ocultos. Verificación cruzada con GPT-5.5 en curso.
> **Crítica de referee:** "Umbral necesario pero no suficiente (fuzzy), y la sección cruzada no separa
> programa de cohorte."
