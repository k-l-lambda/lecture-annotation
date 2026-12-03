<!-- page 53 -->

# Chapter 3 · Exercises for Prologue and Act I

## Prologue: Newtonian Ultimate Equality ($\simeq$)

1. (This is a model of how an “ultimate equality”—see Prologue—becomes an equality.) Sketch a cube of side $x$, hence of volume $\mathcal{V} = x^3$. In the same picture, keeping one vertex fixed, sketch a slightly larger cube with side $x + \delta x$. If $\delta\mathcal{V}$ is the resulting increase in volume, use your sketch to deduce that as $\delta x$ vanishes,

   $$\delta\mathcal{V} \simeq 3x^2\,\delta x \quad \Longrightarrow \quad \frac{d\mathcal{V}}{dx} \simeq \frac{\delta\mathcal{V}}{\delta x} \simeq 3x^2 \quad \Longrightarrow \quad \frac{d\mathcal{V}}{dx} \simeq 3x^2.$$

   But *the quantities in the final ultimate equality are independent of* $\delta x$, so they are equal:

   $$(x^3)' = \frac{d\mathcal{V}}{dx} = 3x^2.$$

2. (This example is taken from Needham 1993.) Let $c = \cos\theta$ and $s = \sin\theta$. In the first quadrant of $\mathbb{R}^2$, draw a point $p = (c, s)$ on the unit circle. Now let $p$ rotate by a small (ultimately vanishing) angle $\delta\theta$. With one vertex at $p$, draw the small triangle whose sides are $\delta c$ and $\delta s$. By emulating the Newtonian geometrical argument in the Prologue, *instantly and simultaneously* deduce that

   $$\frac{ds}{d\theta} = c \qquad \textit{and} \qquad \frac{dc}{d\theta} = -s.$$

3. (This example is taken from Needham 1993.) Let $L$ be a general line through the point $(a, b)$ in the first quadrant of $\mathbb{R}^2$, and let $\mathcal{A}$ be the area of the triangle bounded by the $x$-axis, the $y$-axis, and $L$.

   (i) Use ordinary calculus to find the position of $L$ that minimizes $\mathcal{A}$, and show that $\mathcal{A}_{\min} = 2ab$.

   (ii) Use Newtonian reasoning to solve the problem *instantly*, without calculation! (Hints: Let $\delta\mathcal{A}$ be the change in the area resulting from a small (ultimately vanishing) rotation $\delta\theta$ of $L$. *By drawing* $\delta\mathcal{A}$ in the form of two triangles, and observing that each triangle is ultimately equal to a sector of a circle, write down an ultimate equality for $\delta\mathcal{A}$ in terms of $\delta\theta$. Now set $\delta\mathcal{A} = 0$.)

4. The following problem is taken from Arnol’d (1990, p. 28), which also contains the solution. Evaluate the limit

   $$\lim_{x \to 0} \frac{\sin \tan x - \tan \sin x}{\sin^{-1} \tan^{-1} x - \tan^{-1} \sin^{-1} x},$$

   (i) using *any* traditional method you can think of. (We would be remiss if we did not wish you the best of British luck in this endeavour! Arnol’d notes that the *only* mathematician who was ever able to solve this problem quickly was the Fields Medalist, Gerd Faltings.)

   (ii) using Newtonian geometrical reasoning.

![page 53 image 0](assets/page053_img00.jpg)

<!-- page 54 -->

## Euclidean and Non-Euclidean Geometry

5. It is not known with certainty how the Babylonians generated the Pythagorean triples in [1.2], but, 1500 years later, Euclid (around 300 BCE) was the first to state and prove the most general formulas for such triples. Half a millennium after that, Diophantus[^1] (around 250 CE) was the first to use a *geometrical construction*[^2] to systematically generate ***rational points*** on the unit circle, meaning points with rational coordinates. These rational points can then be used to generate Pythagorean triples, as follows.

   (i) Let $L$ be the line $y = m(x + 1)$ through the point $(-1, 0)$ of the unit circle $\mathcal{C}$, and let $(X, Y)$ be the second intersection point of $L$ and $\mathcal{C}$. Prove that

   $$X = \frac{1 - m^2}{1 + m^2} \quad \text{and} \quad Y = \frac{2m}{1 + m^2}.$$

   (ii) Deduce that *if the slope $m = (q/p)$ is rational, then so are $X$ and $Y$*:

   $$X = \frac{p^2 - q^2}{p^2 + q^2} \quad \text{and} \quad Y = \frac{2pq}{p^2 + q^2}.$$

   (iii) Deduce that if $(a, b, h)$ is an arbitrary Pythagorean triple, then

   $$\frac{a}{h} = \frac{p^2 - q^2}{p^2 + q^2} \quad \text{and} \quad \frac{b}{h} = \frac{2pq}{p^2 + q^2},$$

   for some integers $p$ and $q$.

   (iv) Deduce that the most general Pythagorean triple is given by the following formulas, first stated by Euclid:

   $$a = (p^2 - q^2)r \quad \text{and} \quad b = 2pqr \quad \text{and} \quad h = (p^2 + q^2)r,$$

   where $p, q, r$ are arbitrary integers.

6. Use (1.3) to deduce that as the size of a triangle on the sphere shrinks to nothing, it ultimately appears to the inhabitants of the sphere to be *Euclidean*, i.e., with angle sum equal to $\pi$.

7. Let $p$ and $q$ be distinct, nonantipodal points on the sphere, and consider the unique great circle $\mathcal{C}$ through them. Let $m_1$ and $m_2$ be the midpoints of the two arcs into which $\mathcal{C}$ is split by $p$ and $q$. Show that the locus of points that are equidistant from $p$ and $q$ is the great circle through $m_1$ and $m_2$ that cuts $\mathcal{C}$ orthogonally: this is the generalized “perpendicular bisector” of $pq$. (*Hint*: while it is mathematically immaterial, it can be *psychologically* helpful to imagine that the sphere has been rotated so that $p$ and $q$ lie on the equator.)

8. If the sides of a triangle on the unit sphere $\mathbb{S}^2$ are each less than $\pi$, show that the triangle is contained within a hemisphere. (*Hint*: while it is mathematically immaterial, it can be *psychologically* helpful to imagine that the sphere has been rotated so that one vertex is at the north pole.)

9. One of the characteristics of the Euclidean plane is that it possesses ***regular tessellations***: it can be ***tiled*** (completely filled, without any gaps) by regular polygons. There are precisely three such regular tessellations of the plane, using equilateral triangles, squares, or regular

[^1]: For the little that is known of his life, see Stillwell (2010, §3.6).
[^2]: This is the prototype of Newton’s method of generating rational points on *cubic* curves, using chords and tangents. See Stillwell (2010, §3.5).

*[The preview ends here: in the printed book page 25 breaks off in the middle of Exercise 9. Nothing further is included.]*
