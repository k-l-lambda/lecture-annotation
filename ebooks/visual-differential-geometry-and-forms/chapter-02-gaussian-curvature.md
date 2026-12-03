<!-- page 46 -->

![page 46 image 1](assets/page046_img01.jpg)

# Chapter 2 · Gaussian Curvature

## 2.1 Introduction

The proportionality constant,

$$\mathcal{K} = +\frac{1}{R^2},$$

that enters into Spherical Geometry via Harriot’s result (1.3), is called the ***Gaussian curvature***[^1] of the sphere. The smaller the radius $R$, the more tightly curved is the surface of the sphere, and the greater the value of the Gaussian curvature $\mathcal{K}$.

Likewise, in Hyperbolic Geometry the negative constant

$$\mathcal{K} = -\frac{1}{R^2}$$

occurring in (1.8) is *again* called the Gaussian curvature, for reasons we shall explain shortly.

This intrinsic[^2] concept $\mathcal{K}$ was announced by Gauss (after a decade of private investigation) in his revolutionary “General Investigations of Curved Surfaces,”[^3] published in 1827.

*[Figure: Portrait of Carl Friedrich Gauss]*

**[2.1]** *Carl Friedrich Gauss (1777–1855).*

![page 46 image 0](assets/page046_img00.jpg)

As we now explain, Gauss introduced this concept to measure the *curvature at each point* of a general, irregular surface such as that depicted in [1.9]. This one idea of curvature will dominate all that is to come. According to Harriot’s and Lambert’s results (1.8),

$$\mathcal{K} = \frac{\mathcal{E}(\Delta)}{\mathcal{A}(\Delta)} = \textit{angular excess per unit area.}$$

In both Spherical and Hyperbolic Geometry this interpretation holds for a triangle $\Delta$ of any size and any location. But on a more general surface such as in [1.9] this definition makes no sense, for even the *sign* of $\mathcal{E}$ varies between triangles, such as $\Delta_1$ and $\Delta_2$, that reside in different parts of the surface.

[^1]: Also called the ***Gauss curvature***, ***intrinsic curvature***, ***total curvature***, or just plain ***curvature***.
[^2]: As we shall discuss later, Olinde Rodrigues had arrived at and published the same concept as early as 1815, but from an *extrinsic* point of view. Gauss was not aware that he had been anticipated in this way.
[^3]: Gauss (1827).



<!-- page 47 -->

*[Figure: Photograph of an inflatable swimming pool ring (torus) with two sequences of nested geodesic triangles drawn on its surface: one shrinking towards a point $q$ near the inner rim, and another (marked with inward-pointing arrows) shrinking towards a point $p$ on the outer surface.]*

**[2.2]** *The Gaussian curvature $\mathcal{K}(p)$ at a point is the angular excess per unit area as a geodesic triangle shrinks to that point. In this example, $\mathcal{K}(p) > 0$ and $\mathcal{K}(q) < 0$.*

![page 47 image 0](assets/page047_img00.jpg)

To define the Gaussian curvature *at* a point $p$ on such a surface we now imagine a small geodesic triangle $\Delta_p$ containing $p$, and then allow the triangle to shrink down towards $p$.

Using the construction of geodesics discovered in the previous section, [2.2] depicts such a sequence of shrinking triangles, converging towards a point on the surface of an inflatable swimming pool ring, the mathematical name for which is a *torus*. We now define the Gaussian curvature $\mathcal{K}(p)$ at $p$ to be the limit as this triangle shrinks down towards $p$:

$$\boxed{\mathcal{K}(p) = \lim_{\Delta_p \to p} \frac{\mathcal{E}(\Delta_p)}{\mathcal{A}(\Delta_p)} = \textit{angular excess per unit area at } p.} \tag{2.1}$$

At this stage it is *not* meant to be obvious to you that this limit exists, independently of the shape of the triangle and the precise manner in which it shrinks; this will be proved later. As our drama unfolds we shall discover several other ways[^4] of interpreting the Gaussian curvature and of calculating its value in concrete cases.

[^4]: For a mathematical concept to be truly fundamental it must lie at the intersection of different branches of mathematics. Thus it is to be expected that each of these branches will provide a seemingly distinct yet equally natural way of looking at one and the same concept.


<!-- page 48 -->

*[Figure: Three 3D wireframe surfaces illustrating Gaussian curvature at a point $p$: a saddle-shaped surface labeled $\mathcal{K}(p) < 0$, a hill-shaped surface labeled $\mathcal{K}(p) > 0$, and a singly curved sheet labeled $\mathcal{K}(p) = 0$]*

**[2.3]** *The Gaussian curvature $\mathcal{K}$ is the local angular excess per unit area: its sign is negative if the surface looks like a saddle, positive if it's like a hill, and it vanishes if it's like a curled piece of paper.*

The definition in (2.1) extends beyond triangles. If we replace $\Delta_p$ with a small $n$-gon then (see Ex. 10),

$$
\boxed{\mathcal{E}(n\text{-gon}) \equiv [\text{angle sum}] - (n - 2)\pi,} \tag{2.2}
$$

and the interpretation of curvature in (2.1) as *angular excess per unit area* applies without change.

Inspection of the inflatable pool ring in [2.2] should make it clear that $\mathcal{K}(p) > 0$ at every point $p$ on the outer half, where the immediate neighbourhood of $p$ resembles a hill, whereas $\mathcal{K}(q) < 0$ at every point $q$ on the inner half, where the immediate neighbourhood of $q$ resembles a saddle. Figure [2.3] summarizes this.

## 2.2 The Circumference and Area of a Circle

But why is $\mathcal{K}(p)$ so important? Yes, clearly it controls small triangles to some extent, but there is so much more to geometry than just triangles! The answer is that while we may have chosen to define $\mathcal{K}(p)$ (for the moment) in terms of small triangles, we will gradually discover that the curvature has an iron grip over *every* aspect of geometry within the surface. Let us give just two examples for now.

In [1.9] we indicated how a “circle of radius $r$” centred at $c$ could be defined by taking the end $p$ of a geodesic segment $cp$ of fixed length $r$ and swinging it fully around $c$. Let us calculate the circumference $C(r)$ of such a circle constructed on the sphere of radius $R$.

Referring to [2.4], we see that

$$
\rho = R \sin \phi \quad \text{and} \quad \phi = \frac{r}{R} \implies C(r) = 2\pi R \sin(r/R). \tag{2.3}
$$

*[Figure: A sphere of radius $R$ showing a circle on its surface centred at pole $c$ and passing through $p$, with geodesic radius $r$ along the surface, Euclidean radius $\rho$ perpendicular to the vertical axis, dashed radius $R$ from the sphere's centre, and central angle $\phi$]*

**[2.4]** *A circle of radius $r$ on a sphere of radius $R$ has circumference $C(r)$, given by $C(r) = 2\pi R \sin(r/R)$.*

Just as the curvature governs the departure of the angle sum of a triangle from the Euclidean prediction of $\pi$, so too does it govern the departure of $C(r)$ from the Euclidean prediction of $2\pi r$. To see this, recall the power series for sine:

<!-- page 49 -->

$$\sin \phi = \phi - \frac{1}{3!}\phi^3 + \frac{1}{5!}\phi^5 + \cdots .$$

Thus, as $\phi$ vanishes,

$$\phi - \sin \phi \simeq \frac{1}{6}\phi^3.$$

(We remind the reader that here, $\simeq$ denotes Newton's concept of ***ultimate equality***, as introduced in the Prologue.) It follows from (2.3) that as $r$ shrinks to zero,

$$2\pi r - C(r) = 2\pi R[(r/R) - \sin(r/R)] \simeq \frac{\pi r^3}{3R^2}.$$

In other words, the inhabitants of $S^2$ can now determine the curvature of their world by examining the circumference of a small circle, just as easily as they previously could by examining the angles of a small triangle:

$$\boxed{\mathcal{K} \simeq \frac{3}{\pi} \left[ \frac{2\pi r - C(r)}{r^3} \right] .} \tag{2.4}$$

Remarkably, as we will be able to show much later, in Act IV, this formula continues to correctly measure the Gaussian curvature on a *general* surface! (Note that the power of $r$ in the denominator could have been anticipated: we know that $\mathcal{K}$ has dimensions of $1/(\text{length})^2$, and circumference is a length, so we require $(\text{length})^3$ in the denominator.)

Continuing with this example, let us instead examine the *area* $\mathcal{A}(r)$ of the polar cap bounded by this circle. Again it is the curvature that governs how the area departs from the Euclidean prediction of $\pi r^2$. With the assistance of the formula for the polar cap (see Ex. 10, p. 85) it is not hard to verify [exercise] that, in fact,

$$\boxed{\mathcal{K} \simeq \frac{12}{\pi} \left[ \frac{\pi r^2 - \mathcal{A}(r)}{r^4} \right] .} \tag{2.5}$$

And *again* this formula turns out to be universal! (Again, the same reasoning as above explains the fourth power in the denominator.)

While we are not yet in a position to prove the universality of (2.4) and (2.5), we can at least see that they do indeed yield the correct *sign* at each point of a variably curved surface, such as that shown in [1.9]. For if the immediate vicinity of a point on such a surface is positively curved, then it is hill-shaped near that point (as it is everywhere in the region of [1.9] containing $\Delta_1$). Thus both the circumference and area of a small circle centred there will indeed be squeezed by the curvature and be *less* than they would have been in a flat Euclidean plane. Thus, both the preceding formulas yield $\mathcal{K} > 0$, as they should.

On the other hand, if the surface is saddle-shaped near the point, the opposite happens. Recall that we pointed out in [1.9] that a circle drawn in the saddle-shaped part of the surface (where $\Delta_2$ is located) will have $C(r) > 2\pi r$. To grasp this, stand up and hold one arm out at right angles to your body. If you spin around on your heels, the tip of your hand will trace out a horizontal circle. Now repeat this pirouette, but this time wave your arm up and down as you turn; clearly the tip of hand has travelled *further* than before. But this waving up and down is just what happens when we trace out a circle on a saddle-shaped surface, and therefore both of the preceding formulas yield $\mathcal{K} < 0$, as they should.

<!-- page 50 -->

*[Figure: Two 3D shaded surfaces of revolution with grid lines: on the left, a spindle-shaped surface with pointed spikes at the top and bottom poles; on the right, a barrel-shaped surface with open circular edges at the top and bottom.]*

**[2.5]** *Nonspherical surfaces of revolution exist that possess constant positive curvature, but these necessarily have either spikes or edges.*

![page 50 image 0](assets/page050_img00.jpg)

We have said that curvature has an “iron grip” on geometry, but just how absolute is this control? For example, if we know that a patch of surface has constant positive curvature $\mathcal{K} = (1/R^2)$, must it in fact be a portion of a sphere of radius $R$? Well, take a ping pong ball and cut it in half—now flex one of the hemispheres slightly. Clearly we have obtained a new *non*spherical patch of surface, but since we have not stretched distances within the surface, geodesics and angles are unchanged, and therefore according to the definition (2.1) the curvature $\mathcal{K}$ has not changed. Thus we certainly can obtain at least patches of surface of constant curvature that are not extrinsically spherical, although they all have identical intrinsic geometry.

Figure [2.5] illustrates that even if we restrict attention just to surfaces of revolution, the sphere is not the only one of constant positive curvature. In fact there is an entire family of such surfaces, with the sphere representing the boundary case between the two illustrated types (see Ex. 22, p. 89). Though they hardly look like spheres, an intelligent ant living on either of these surfaces would never know that she wasn’t living on a sphere. Well, that’s almost true: eventually she might discover sharp creases or spikes at which the surface is not smooth, or else she might run into an edge where the surface ends. In 1899 Heinrich Liebmann proved[^5] that if a surface of constant positive curvature does not suffer from these defects then it can *only* be a sphere.

Ignoring such superficial extrinsic differences, can two surfaces have *constant* positive curvature $\mathcal{K} = (1/R^2)$ and yet have genuinely different *intrinsic* geometries? More explicitly, if our intelligent ant were suddenly transported from one surface to the other, could she devise an experiment to discover that her world had changed? In 1839 Minding (one of Gauss’s few students) discovered the answer: “no!” In other words, Minding found[^6] that if two surfaces have *constant* positive curvature $\mathcal{K} = (1/R^2)$ then their intrinsic geometries are locally *identical* to that of the sphere of radius $R$.

We have discussed the fact that the inner rim of the pool ring in [2.2] has negative curvature, but it is not *constant* negative curvature. Indeed, if $C$ is the circle of contact between the ring and the ground, separating the inner and outer halves, then it’s clear that the negative curvature $\mathcal{K}(q)$

[^5]: The proof will have to wait till Section 38.11.
[^6]: The proof will have to wait till Act IV (Exercise 7, p. 336).


<!-- page 51 -->

must die away to zero as $q$ approaches $C$, switching to positive if $q$ crosses over $C$ to the outer half. (This is investigated in Act II: Ex. 23, page 89.)

In fact there do exist surfaces that have constant negative curvature. Eugenio Beltrami (whom we shall meet properly shortly) called all such surfaces ***pseudospherical***, in honour of the simplest exemplar, the ***pseudosphere***,[^7] shown in [2.6]. (The precise construction of this surface will be explained in Act II, but it is the surface of revolution generated by a curve called the ***tractrix***, which was first investigated by Newton, in 1676.) If $R$ is the radius of the circular base of the pseudosphere then (as we shall prove later) the constant negative value of the curvature over the entire surface is $\mathcal{K} = -(1/R^2)$.

*[Figure: 3D shaded surface of revolution representing a pseudosphere, flaring out to a circular base at the bottom and tapering upwards]*

**[2.6]** *The* **pseudosphere** *of base radius $R$ has constant negative curvature $\mathcal{K} = -(1/R^2)$.*

![page 51 image 0](assets/page051_img00.jpg)

While the name of this surface is too established to be changed, it is perhaps unfortunate. As you see, it is certainly not closed like the sphere. In fact we shall prove later in the book that no closed pseudospherical surfaces can exist. Further, we see that while the pseudosphere extends upwards indefinitely, it has a circular edge at its base. It turns out to be impossible to extend the pseudosphere beyond this edge while maintaining its constant negative curvature. This is no accident: in 1901 David Hilbert proved that if a surface of constant negative curvature is to be embedded within ordinary Euclidean 3-space then it must *necessarily* have an edge beyond which it cannot be extended.

Minding’s result applies here too: if two patches of surfaces have constant negative curvature $\mathcal{K} = -(1/R^2)$ then their intrinsic geometry is *identical* to that of the pseudosphere of radius $R$.

To sum up, if a surface has constant curvature $\mathcal{K}$ (positive or negative) then this single number determines the intrinsic geometry of the surface *completely*.

But what of more typical surfaces, within which the curvature varies? While the control of the curvature remains very great, it is no longer absolute: it is possible for two surfaces to have different intrinsic geometries while still having identical curvatures at corresponding points. (A concrete example is provided in Ex. 19, p. 224.)

## 2.3 The Local Gauss–Bonnet Theorem

Recall Harriot’s 1603 result (1.3) on the sphere: *the angular excess of a triangle is the curvature times the area*, which we may think of as the total amount of curvature residing within the triangle.

The ***Local***[^8] ***Gauss–Bonnet Theorem***, as originally stated by Gauss in the *Disquisitiones Generales* of 1827, is a stunning generalization of this result to a geodesic[^9] triangle $\Delta$ on a *general* curved

[^7]: This surface, also known as the ***tractroid***, was first investigated by Huygens in 1693; see Stillwell (2010, p. 345).
[^8]: Here the word “local” does not signify infinitesimal, but instead distinguishes this result from a subsequent “global” version that applies to an *entire*, closed surface.
[^9]: In 1865 Bonnet generalized the formula to nongeodesic triangles, hence the name of the theorem. The most general version of the theorem will not be proved until the end of Act IV (Ex. 6, p. 336).


<!-- page 52 -->

surface of variable curvature, illustrated in [2.7]. It says that the angular excess of such a triangle is simply the *total curvature* inside it:

$$\boxed{\mathcal{E}(\Delta) = \alpha + \beta + \gamma - \pi = \iint_{\Delta} \mathcal{K} \, \mathrm{d}\mathcal{A}.} \tag{2.6}$$

In the case of the sphere, $\mathcal{K} = 1/R^2$, so (2.6) yields Harriot’s Formula (1.3) as a very special case.

*[Figure: A shaded curved surface showing a geodesic triangle Δ with interior angles α, β, and γ.]*

**[2.7]** *A general geodesic triangle on a general surface.*

*[Figure: Two diagrams [a] and [b] of a geodesic triangle on a curved surface. In [a], a dashed geodesic splits the triangle into two subtriangles Δ₁ (with angles α, β₁, γ₁) and Δ₂ (with angles α₂, β, γ₂). In [b], the triangle is further subdivided by dashed geodesics into many smaller subtriangles.]*

**[2.8] [a]** *Angular excess is additive:* $\mathcal{E}(\Delta) = \mathcal{E}(\Delta_1) + \mathcal{E}(\Delta_2)$. **[b]** *This persists if we continue subdividing triangles:* $\mathcal{E}(\Delta) = \sum \mathcal{E}(\Delta_i)$.

To see why this is so, first recall our original definition of curvature, (2.1). As the triangle $\Delta_p$ shrinks towards a point $p$ on $\mathcal{S}$,

$$\mathcal{E}(\Delta_p) \simeq \mathcal{K}(p)\,\mathcal{A}(\Delta_p). \tag{2.7}$$

The key fact is that the angular excess is *additive*.

In [2.8a] a geodesic segment (dashed) has been drawn from one vertex of $\Delta$ to an arbitrary point on the opposite edge, thereby splitting $\Delta$ into two geodesic subtriangles, $\Delta_1$ and $\Delta_2$. Observing that $\beta_1 + \alpha_2 = \pi$, we find that

$$\mathcal{E}(\Delta_1) + \mathcal{E}(\Delta_2) = [\alpha + \beta_1 + \gamma_1 - \pi] + [\alpha_2 + \beta + \gamma_2 - \pi] = \alpha + \beta + \gamma_1 + \gamma_2 - \pi,$$

and therefore

$$\boxed{\mathcal{E}(\Delta) = \mathcal{E}(\Delta_1) + \mathcal{E}(\Delta_2).}$$

These subtriangles may then be subdivided in their turn, and so on and so forth, yielding [2.8b], and the additive property ensures that $\mathcal{E}(\Delta) = \sum \mathcal{E}(\Delta_i)$. As the subdivision becomes finer and finer, the curvature varies less and less within each $\Delta_i$, approaching the constant value $\mathcal{K}_i$, and in this limit (2.7) yields $\mathcal{E}(\Delta) \simeq \sum \mathcal{K}_i \mathcal{A}_i$, and so we arrive at the Local Gauss–Bonnet Theorem, (2.6).
