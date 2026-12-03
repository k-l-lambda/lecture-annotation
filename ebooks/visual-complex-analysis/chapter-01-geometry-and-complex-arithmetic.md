<!-- page 46 -->

![Five spherical diagrams with latitude and longitude lines arranged diagonally across the top right](assets/page046_fig01.jpg)

*Five spherical diagrams with latitude and longitude lines arranged diagonally across the top right*

# 1 Geometry and Complex Arithmetic

## 1.1 Introduction

### 1.1.1 Historical Sketch

Half a millennium has elapsed since complex numbers were first discovered. Here, as the reader is probably already aware, the term *complex number* refers to an entity of the form $a + ib$, where $a$ and $b$ are ordinary real numbers and, unlike any ordinary number, $\mathrm{i}$ has the property that $\mathrm{i}^2 = -1$. This discovery would ultimately have a profound impact on the whole of mathematics, unifying much that had previously seemed disparate, and explaining much that had previously seemed inexplicable. Despite this happy ending—in reality the story continues to unfold to this day—progress following the initial discovery of complex numbers was painfully slow. Indeed, relative to the advances made in the nineteenth century, *little was achieved during the first 250 years of the life of the complex numbers*.

How is it possible that complex numbers lay dormant through ages that saw the coming and the passing of such great minds as Descartes, Fermat, Leibniz, and even the visionary genius of Newton? The answer appears to lie in the fact that, far from being embraced, complex numbers were initially greeted with suspicion, confusion, and even hostility.

Girolamo Cardano's *Ars Magna*, which appeared in 1545, is conventionally taken to be the birth certificate of the complex numbers. Yet in that work Cardano introduced such numbers only to immediately dismiss them as “subtle as they are useless”. As we shall discuss, the first substantial calculations with complex numbers were carried out by Rafael Bombelli, appearing in his *L'Algebra* of 1572. Yet here too we find the innovator seemingly disowning his discoveries (at least initially), saying that “the whole matter seems to rest on sophistry rather than truth”. As late as 1702, Leibniz described $\mathrm{i}$, the square root of $-1$, as “that amphibian between existence and nonexistence”. Such sentiments were echoed in the terminology of the period. To the extent that they were discussed at all, complex

<!-- page 47 -->

![The Complex Plane showing points representing complex numbers such as $3i$, $4+3i$, $4$, $2-2i$, $-2-3i$, $-7+i$, and $0$ on a grid.](assets/page047_fig01.jpg)

*The Complex Plane showing points representing complex numbers such as $3i$, $4+3i$, $4$, $2-2i$, $-2-3i$, $-7+i$, and $0$ on a grid.*

**[1.1]** The complex plane enables us to visualize the abstract complex number $a + ib$ as a simple point in the plane, with Cartesian coordinates $(a, b)$.

numbers were called "impossible" or "imaginary", the latter term having (unfortunately) lingered to the present day$^1$. Even in 1770 the situation was still sufficiently confused that it was possible for so great a mathematician as Euler to mistakenly argue that $\sqrt{-2}\sqrt{-3} = \sqrt{6}$.

The root cause of all this trouble seems to have been a psychological or philosophical block. How could one investigate these matters with enthusiasm or confidence when nobody felt they knew the answer to the question, "What is a complex number?"

A satisfactory answer to this question was only found at the end of the eighteenth century$^2$. Independently, and in rapid succession, Wessel, Argand, and Gauss all recognized that complex numbers could be given a simple, concrete, geometric interpretation as points (or vectors) in the plane: The mystical quantity $a + ib$ should be viewed simply as the point in the $xy$-plane having Cartesian coordinates $(a, b)$, or equivalently as the vector connecting the origin to that point. See [1.1]. When thought of in this way, the plane is denoted $\mathbb{C}$ and is called the *complex plane*$^3$.

The operations of adding or multiplying two complex numbers could now be given equally definite meanings as geometric operations on the two

$^1$ However, an "imaginary number" now refers to a real multiple of i, rather than to a general complex number. Incidentally, the term "real number" was introduced precisely to distinguish such a number from an "imaginary number".

$^2$ Wallis almost hit on the answer in 1673; see Stillwell (2010, §14.4) for a detailed account of this interesting near miss.

$^3$ Also known as the "Gauss plane" or the "Argand plane".

<!-- page 48 -->

![Geometric addition of complex numbers A and B resulting in A+B; Geometric multiplication of complex numbers A and B resulting in AB](assets/page048_fig01.jpg)

*Geometric addition of complex numbers A and B resulting in A+B; Geometric multiplication of complex numbers A and B resulting in AB*

**[1.2]** **[a]** Geometrically, the sum of the complex numbers A and B is the diagonal of the parallelogram with sides A and B. **[b]** Geometrically, the length of the **product** of A and B is the product of their separate lengths, and its angle is the sum of their separate angles.

corresponding points (or vectors) in the plane. The rule for addition is illustrated in [1.2a]:

$$\text{The sum } A + B \text{ of two complex numbers is given by the parallelogram}$$
$$\text{rule of ordinary vector addition.} \tag{1.1}$$

Note that this is consistent with [1.1], in the sense that $4 + 3\text{i}$ (for example) is indeed the sum of $4$ and $3\text{i}$.

Figure [1.2b] illustrates the much less obvious rule for multiplication:

$$\text{The length of } AB \text{ is the product of the lengths of A and B, and the angle}$$
$$\text{of } AB \text{ is the sum of the angles of A and B.} \tag{1.2}$$

This rule is not forced on us in any obvious way by [1.1], but note that it is at least consistent with it, in the sense that $3\text{i}$ (for example) is indeed the product of $3$ and $\text{i}$. Check this for yourself. As a more exciting example, consider the product of $\text{i}$ with itself. Since $\text{i}$ has unit length and angle $(\pi/2)$, $\text{i}^2$ has unit length and angle $\pi$. Thus $\text{i}^2 = -1$.

The publication of the geometric interpretation by Wessel and by Argand went all but unnoticed, but the reputation of Gauss (as great then as it is now) ensured wide dissemination and acceptance of complex numbers as points in the plane. Perhaps less important than the details of this new interpretation (at least initially) was the mere fact that there now existed *some* way of making sense of these numbers— that they were now *legitimate* objects of investigation. In any event, the floodgates of invention were about to open.

It had taken more than two and a half centuries to come to terms with complex numbers, but the development of a beautiful new theory of how to do calculus with such numbers (what we now call *complex analysis*) was astonishingly rapid. Most of the fundamental results were obtained (by Cauchy, Riemann, and others) between 1814 and 1851—a span of less than forty years!

<!-- page 49 -->

Other views of the history of the subject are certainly possible. For example, Stewart and Tall (2018) suggest that the geometric interpretation$^4$ was somewhat incidental to the explosive development of complex analysis. However, it should be noted that Riemann's ideas, in particular, would simply not have been possible without prior knowledge of the geometry of the complex plane.

### 1.1.2 Bombelli's "Wild Thought"

The power and beauty of complex analysis ultimately springs from the multiplication rule (1.2) in conjunction with the addition rule (1.1). These rules were first discovered by Bombelli in symbolic form; more than two centuries passed before the complex plane revealed figure [1.2]. Since we merely plucked the rules out of thin air, let us return to the sixteenth century in order to understand their algebraic origins.

Many texts seek to introduce complex numbers with a convenient historical fiction based on solving quadratic equations,

$$x^2 = mx + c. \tag{1.3}$$

Two thousand years BCE, it was already known that such equations could be solved using a method that is equivalent to the modern formula,

$$x = \frac{1}{2} \left[ m \pm \sqrt{m^2 + 4c} \right].$$

But what if $m^2 + 4c$ is negative? This was the very problem that led Cardano to consider square roots of negative numbers. Thus far the textbook is being historically accurate, but next we read that the need for (1.3) to always have a solution *forces* us to take complex numbers seriously. This argument carries almost as little weight now as it did in the sixteenth century. Indeed, we have already pointed out that Cardano did not hesitate to discard such "solutions" as useless.

It was not that Cardano lacked the imagination to pursue the matter further, rather he had a fairly compelling reason *not to*. For the ancient Greeks mathematics was synonymous with geometry, and this conception still held sway in the sixteenth century. Thus an algebraic relation such as (1.3) was not so much thought of as a problem in its own right, but rather as a mere vehicle for solving a genuine problem of geometry. For example, (1.3) may be considered to represent the problem of finding the intersection points of the parabola $y = x^2$ and the line $y = mx + c$. See [1.3a].

In the case of $L_1$ the problem has a solution; algebraically, $(m^2 + 4c) > 0$ and the two intersection points are given by the formula above. In the case of $L_2$ the problem clearly does *not* have a solution; algebraically, $(m^2 + 4c) < 0$ and the absence of

^4 We must protest one piece of their evidence: Although Wallis did attempt a geometric interpretation of complex numbers in 1673, he did *not* hit upon the "correct" picture; see footnote 2.

<!-- page 50 -->

![Two graphs labeled a and b. Graph a shows a parabola and two dashed lines $L_1$ and $L_2$ intersecting it at different points. Graph b shows a cubic curve and a dashed line intersecting it.](assets/page050_fig01.jpg)

*Two graphs labeled [a] and [b]. Graph [a] shows a parabola and two dashed lines $L_1$ and $L_2$ intersecting it at different points. Graph [b] shows a cubic curve and a dashed line intersecting it.*

[1.3] [a] While some lines intersect a parabola, some do not, so the quadratic equation $x^2 = mx + c$ may or may not have solutions. [b] But $x^3 = mx + c$ must always have a solution.

solutions is correctly manifested by the occurrence of "impossible" numbers in the formula.

It was not the quadratic that forced complex numbers to be taken seriously, it was the cubic,

$$x^3 = 3px + 2q.$$

[Ex. 1 shows that a general cubic can always be reduced to this form.] This equation represents the problem of finding the intersection points of the cubic curve $y = x^3$ and the line $y = 3px + 2q$. See [1.3b]. Building on the work of del Ferro and Tartaglia, Cardano's *Ars Magna* showed that this equation could be solved by means of a remarkable formula [see Ex. 2]:

$$x = \sqrt[3]{q + \sqrt{q^2 - p^3}} + \sqrt[3]{q - \sqrt{q^2 - p^3}}.$$ \tag{1.4}

Try it yourself on $x^3 = 6x + 6$.

Some thirty years after this formula appeared, Bombelli recognized that there was something strange and paradoxical about it. First note that if the line $y = 3px + 2q$ is such that $p^3 > q^2$ then the formula involves complex numbers. For example, Bombelli considered $x^3 = 15x + 4$, which yields

$$x = \sqrt[3]{2 + 11i} + \sqrt[3]{2 - 11i}.$$

In the previous case of [1.3a] this merely signalled that the geometric problem had no solution, but in [1.3b] it is clear that the line will *always* hit the curve! In fact inspection of Bombelli's example yields the solution $x = 4$.

As he struggled to resolve this paradox, Bombelli had what he called a "wild thought": perhaps the solution $x = 4$ could be recovered from the above expression if $\sqrt[3]{2 + 11i} = 2 + ni$ and $\sqrt[3]{2 - 11i} = 2 - ni$. Of course for this to work he would

<!-- page 51 -->

have to assume that the addition of two complex numbers $A = a + i\tilde{a}$ and $B = b + i\tilde{b}$ obeyed the plausible rule,

$$A + B = (a + i\tilde{a}) + (b + i\tilde{b}) = (a + b) + i(\tilde{a} + \tilde{b}). \tag{1.5}$$

Next, to see if there was indeed a value of $n$ for which $\sqrt[3]{2 + 11i} = 2 + in$, he needed to calculate $(2 + in)^3$. To do so he assumed that he could multiply out brackets as in ordinary algebra, so that

$$(a + i\tilde{a})(b + i\tilde{b}) = ab + i(a\tilde{b} + \tilde{a}b) + i^2\tilde{a}\tilde{b}.$$

Using $i^2 = -1$, he concluded that the product of two complex numbers would be given by

$$AB = (a + i\tilde{a})(b + i\tilde{b}) = (ab - \tilde{a}\tilde{b}) + i(a\tilde{b} + \tilde{a}b). \tag{1.6}$$

This rule vindicated his "wild thought", for he was now able to show that $(2 \pm i)^3 = 2 \pm 11i$. Check this for yourself.

While complex numbers themselves remained mysterious, Bombelli's work on cubic equations thus established that perfectly real problems required complex arithmetic for their solution.

Just as with its birth, the subsequent development of the theory of complex numbers was inextricably bound up with progress in other areas of mathematics (and also physics). Sadly, we can only touch on these matters in this book; for a full and fascinating account of these interconnections, the reader is instead referred to Stillwell (2010). Repeating what was said in the Preface, we cannot overstate the value of reading Stillwell's book alongside this one.

### 1.1.3 Some Terminology and Notation

Leaving history behind us, we now introduce the modern terminology and notation used to describe complex numbers. The information is summarized in the table below, and is illustrated in [1.4].

| Name | Meaning | Notation |
| :--- | :--- | :--- |
| modulus of $z$ | length $r$ of $z$ | $|z|$ |
| argument of $z$ | angle $\theta$ of $z$ | $\arg (z)$ |
| real part of $z$ | $x$ coordinate of $z$ | $\text{Re}(z)$ |
| imaginary part of $z$ | $y$ coordinate of $z$ | $\text{Im}(z)$ |
| imaginary number | real multiple of $i$ | |
| real axis | set of real numbers | |
| imaginary axis | set of imaginary numbers | |
| complex conjugate of $z$ | reflection of $z$ in the real axis | $\bar{z}$ |

<!-- page 52 -->

![Complex plane showing a complex number $z = x + iy = r\angle\theta$, its real part $x = \text{Re}(z)$, imaginary part $y = \text{Im}(z)$, modulus $r = |z|$, argument $\theta = \arg(z)$, and complex conjugate $\bar{z} = x - iy$.](assets/page052_fig01.jpg)

*Complex plane showing a complex number $z = x + iy = r\angle\theta$, its real part $x = \text{Re}(z)$, imaginary part $y = \text{Im}(z)$, modulus $r = |z|$, argument $\theta = \arg(z)$, and complex conjugate $\bar{z} = x - iy$.*

**[1.4]** *Visual summary of the terminology and notation used to describe complex numbers.*

It is valuable to grasp from the outset that (according to the geometric view) a complex number is a single, indivisible entity—a point in the plane. Only when we choose to describe such a point with numerical coordinates does a complex number appear to be compound or "complex". More precisely, $\mathbb{C}$ is said to be *two dimensional*, meaning that *two* real numbers (coordinates) are needed to label a point within it, but exactly *how* the labelling is done is entirely up to us.

One way to label the points is with Cartesian coordinates (the real part $x$ and the imaginary part $y$), the complex number being written as $z = x + iy$. This is the natural labelling when we are dealing with the addition of two complex numbers, because (1.5) says that the real and imaginary parts of $A+B$ are obtained by adding the real and imaginary parts of $A$ and $B$.

In the case of multiplication, the Cartesian labelling no longer appears natural, for it leads to the messy and unenlightening rule (1.6). The much simpler geometric rule (1.2) makes it clear that we should instead label a typical point $z$ with its polar coordinates, $r = |z|$ and $\theta = \arg z$. In place of $z = x + iy$ we may now write $z = r\angle\theta$, where the symbol $\angle$ serves to remind us that $\theta$ is the angle of $z$. [Although this notation is still used by some, we shall only employ it briefly; later in this chapter we will discover a much better notation (the standard one) which will then be used throughout the remainder of the book.] The geometric multiplication rule (1.2) now takes the simple form,

$$(R\angle\phi)\ (r\angle\theta) = (Rr)\angle(\phi + \theta).\tag{1.7}$$

In common with the Cartesian label $x + iy$, a given polar label $r\angle\theta$ specifies a unique point, but (unlike the Cartesian case) a given point does not have a unique

<!-- page 53 -->

polar label. Since any two angles that differ by a multiple of $2\pi$ correspond to the same direction, a given point has infinitely many different labels:

$$\dots = r \angle (\theta - 4\pi) = r \angle (\theta - 2\pi) = r \angle \theta = r \angle (\theta + 2\pi) = r \angle (\theta + 4\pi) = \dots$$

This simple fact about angles will become increasingly important as our subject unfolds.

The Cartesian and polar coordinates are the most common ways of labelling complex numbers, but they are not the only ways. In Chapter 3 we will meet another particularly useful method, called "stereographic" coordinates.

### 1.1.4 Practice

Before continuing, we strongly suggest that you make yourself comfortable with the concepts, terminology, and notation introduced thus far. To do so, try to convince yourself geometrically (*and/or algebraically*) of each of the following facts:

$$\operatorname{Re}(z) = \tfrac{1}{2}(z + \bar{z}) \quad \operatorname{Im}(z) = \tfrac{1}{2i}(z - \bar{z}) \quad |z| = \sqrt{x^2 + y^2}$$

$$\tan[\arg z] = \frac{\operatorname{Im}(z)}{\operatorname{Re}(z)} \quad z\bar{z} = |z|^2 \quad r \angle \theta = r (\cos\theta + i\sin\theta)$$

Defining $\frac{1}{z}$ by $(1/z) z = 1$, it follows that $\frac{1}{z} = \frac{1}{r\angle\theta} = \frac{1}{r}\angle(-\theta)$.

$$\frac{R\angle\phi}{r\angle\theta} = \frac{R}{r}\angle(\phi - \theta) \quad \frac{1}{(x + iy)} = \frac{x}{x^2 + y^2} - i\frac{y}{x^2 + y^2}$$

$$(1 + i)^4 = -4 \quad (1 + i)^{13} = -2^6(1 + i) \quad (1 + i\sqrt{3})^6 = 2^6$$

$$\frac{(1 + i\sqrt{3})^3}{(1 - i)^2} = -4i \quad \frac{(1 + i)^5}{(\sqrt{3} + i)^2} = -\sqrt{2}\angle-(\pi/12) \quad r \angle \theta = \bar{r \angle(-\theta)}$$

$$\overline{z_1 + z_2} = \bar{z_1} + \bar{z_2} \quad \overline{z_1 z_2} = \bar{z_1} \bar{z_2} \quad \overline{z_1/z_2} = \bar{z_1}/\bar{z_2}.$$

Lastly, establish the so-called generalized triangle inequality:

$$|z_1 + z_2 + \dots + z_n| \leqslant |z_1| + |z_2| + \dots + |z_n|.$$

When does equality hold?

### 1.1.5 Equivalence of Symbolic and Geometric Arithmetic

We have been using the symbolic rules (1.5) and (1.6) interchangeably with the geometric rules (1.1) and (1.2), and we now justify this by showing that they are indeed equivalent. The equivalence of the addition rules (1.1) and (1.5) will be familiar to those who have studied vectors; in any event, the verification is sufficiently straightforward that we may safely leave it to the reader. We therefore only address the equivalence of the multiplication rules (1.2) and (1.6).

<!-- page 54 -->

![Geometric interpretation of complex multiplication showing rotation and expansion of shapes on a coordinate plane, with labels 0, $AC$, $AB$, $A(B+C)$, $B$, $C$, $B+C$.](assets/page054_fig01.jpg)

*Geometric interpretation of complex multiplication showing rotation and expansion of shapes on a coordinate plane, with labels 0, $AC$, $AB$, $A(B+C)$, $B$, $C$, $B+C$.*

[1.5] **A complex number can be interpreted as a rotation and expansion of the plane.** Geometrically, multiplication by a complex number $A = R\angle\phi$ rotates the plane through angle $\phi$, and expands it by $R$, so, in particular, parallelograms are transformed into similar parallelograms. It follows that $A(B + C) = AB + AC$.

First we will show how the symbolic rule may be derived from the geometric rule. To do so we shall rephrase the geometric rule (1.7) in a particularly useful and important way. Let $z$ denote a general point in $\mathbb{C}$, and consider what happens to it—where it moves to—when it is multiplied by a fixed complex number $A = R\angle\phi$. According to (1.7), the length of $z$ is magnified by $R$, while the angle of $z$ is increased by $\phi$. Now imagine that this is done simultaneously to *every* point of the plane:

$$\text{Geometrically, multiplication by a complex number } A = R\angle\phi \text{ is a rotation}$$
$$\text{of the plane through angle } \phi \text{, and an expansion of the plane by factor } R. \tag{1.9}$$

A few comments are in order:

* Both the rotation and the expansion are centred at the origin.
* It makes no difference whether we do the rotation followed by the expansion, or the expansion followed by the rotation.
* If $R < 1$ then the "expansion" is in reality a contraction.

Figure [1.5] illustrates the effect of such a transformation, the lightly shaded shapes being transformed into the darkly shaded shapes. Check for yourself that in this example $A = 1 + i\sqrt{3} = 2\angle\frac{\pi}{3}$.

It is now a simple matter to deduce the symbolic rule from the geometric rule. Recall the essential steps taken by Bombelli in deriving (1.6): (i) $i^2 = -1$; (ii) brackets can be multiplied out, i.e., if $A$, $B$, $C$, are complex numbers then

<!-- page 55 -->

![Diagrams labeled a, b, and c illustrating the geometry of complex multiplication with vectors, right triangles, and angles.](assets/page055_fig01.jpg)

*Diagrams labeled [a], [b], and [c] illustrating the geometry of complex multiplication with vectors, right triangles, and angles.*

**[1.6] Geometric explanation of the geometry of multiplication.** **[a]** $iz = (z \text{ rotated by } \frac{\pi}{2})$. **[b]** $A = 4 + 3i = 5\angle\phi$. **[c]** *Since this shaded triangle is similar to the one in* **[b]**, *we see that multiplication by* $5\angle\phi$ *does indeed rotate the plane by* $\phi$, *and expand it by* $5$.

$A(B + C) = AB + AC$. We have already seen that the geometric rule gives us (i), and figure **[1.5]** now reveals that (ii) is also true, for the simple reason that *rotations and expansions preserve parallelograms*. By the geometric definition of addition, $B + C$ is the fourth vertex of the parallelogram with vertices $0, B, C$. To establish (ii), we merely observe that multiplication by $A$ rotates and expands this parallelogram into another parallelogram with vertices $0, AB, AC$ and $A(B + C)$. This completes the derivation of (1.6).

Conversely, we now show how the geometric rule may be derived from the symbolic rule$^5$. We begin by considering the transformation $z \mapsto iz$. According to the symbolic rule, this means that $(x + iy) \mapsto (-y + ix)$, and **[1.6a]** reveals that $iz$ is $z$ rotated through a right angle. We now use this fact to interpret the transformation $z \mapsto Az$, where $A$ is a general complex number. How this is done may be grasped sufficiently well using the example $A = 4 + 3i = 5\angle\phi$, where $\phi = \tan^{-1}(3/4)$.

$^5$ In every text we have examined this is done using trigonometric identities. We believe that the present argument supports the view that such identities are merely complicated manifestations of the simple rule for complex multiplication.

<!-- page 56 -->

See [1.6b]. The symbolic rule says that brackets can be multiplied out, so our transformation may be rewritten as follows:

$$
\begin{aligned}
z \mapsto Az &= (4 + 3\mathrm{i})z \\
&= 4z + 3(\mathrm{i}z) \\
&= 4z + 3\left(z \text{ rotated by } \frac{\pi}{2}\right) .
\end{aligned}
$$

This is visualized in [1.6c]. We can now see that the shaded triangles in [1.6c] and [1.6b] are *similar*, so multiplication by $5\angle\phi$ does indeed rotate the plane by $\phi$, and expand it by $5$. Done.

## 1.2 Euler's Formula

### 1.2.1 Introduction

It is time to replace the $r\angle\theta$ notation with a much better one that depends on the following miraculous fact:

$$\mathrm{e}^{\mathrm{i}\theta} = \cos\theta + \mathrm{i}\sin\theta \quad ! \tag{1.10}$$

This result was discovered by Leonhard Euler around 1740, and it is called *Euler's formula* in his honour.

Before attempting to explain this result, let us say something of its meaning and utility. As illustrated in [1.7a], the formula says that $\mathrm{e}^{\mathrm{i}\theta}$ is the point on the unit circle at angle $\theta$. Instead of writing a general complex number as $z = r\angle\theta$, we can now write $z = r\mathrm{e}^{\mathrm{i}\theta}$. Concretely, this says that to reach $z$ we must take the unit

![Two diagrams labeled a and b. Diagram a shows a unit circle in the complex plane with points marked at $0$, $\mathrm{e}^{\mathrm{i}\theta}$, $\mathrm{e}^{\mathrm{i}\pi/2} = \mathrm{i}$, $\mathrm{e}^{\mathrm{i}\pi} = -1$, $\mathrm{e}^{-\mathrm{i}\pi/2} = -\mathrm{i}$, and $\mathrm{e}^{\mathrm{i}2\pi} = 1$, along with a vector of length $r$ pointing to $r\mathrm{e}^{\mathrm{i}\theta}$. Diagram b illustrates a curve representing a complex orbit $Z(t)$ with vectors to $Z(t)$, $Z(t+\delta)$, point $M$, and velocity $V(t)$ relative to origin $0$.](assets/page056_fig01.jpg)

*Two diagrams labeled [a] and [b]. Diagram [a] shows a unit circle in the complex plane with points marked at $0$, $\mathrm{e}^{\mathrm{i}\theta}$, $\mathrm{e}^{\mathrm{i}\pi/2} = \mathrm{i}$, $\mathrm{e}^{\mathrm{i}\pi} = -1$, $\mathrm{e}^{-\mathrm{i}\pi/2} = -\mathrm{i}$, and $\mathrm{e}^{\mathrm{i}2\pi} = 1$, along with a vector of length $r$ pointing to $r\mathrm{e}^{\mathrm{i}\theta}$. Diagram [b] illustrates a curve representing a complex orbit $Z(t)$ with vectors to $Z(t)$, $Z(t+\delta)$, point $M$, and velocity $V(t)$ relative to origin $0$.*

[1.7] **[a] Euler's formula** states that $\mathrm{e}^{\mathrm{i}\theta}$ has unit length and points at angle $\theta$; expanding this by $r$, we may reach any complex number. **[b]** The complex velocity $V(t)$ (tangent to the complex orbit $Z(t)$) is ultimately equal to $M/\delta$, as $\delta \to 0$.

<!-- page 57 -->

vector $e^{i\theta}$ that points at $z$, then stretch it by the length of $z$. Part of the beauty of this representation is that the geometric rule (1.7) for multiplying complex numbers now looks almost obvious:

$$(Re^{i\phi})(re^{i\theta}) = Rre^{i(\phi+\theta)}.$$

Put differently, algebraically manipulating $e^{i\theta}$ in the same way as the real function $e^x$ yields true facts about complex numbers.

In order to explain Euler's formula we must first address the more basic question, "What does $e^{i\theta}$ mean?" Surprisingly, many authors answer this by defining $e^{i\theta}$, out of the blue, to be $(\cos\theta + i\sin\theta)$! This gambit is logically unimpeachable, but it is also a low blow to Euler, reducing one of his greatest achievements to a mere tautology. We will therefore give two heuristic arguments in support of (1.10); deeper arguments will emerge in later chapters.

### 1.2.2 Moving Particle Argument

Recall the basic fact that $e^x$ is its own derivative: $\frac{d}{dx} e^x = e^x$. This is actually a defining property, that is, if $\frac{d}{dx} f(x) = f(x)$, and $f(0) = 1$, then $f(x) = e^x$. Similarly, if $k$ is a real constant, then $e^{kx}$ may be defined by the property $\frac{d}{dx} f(x) = kf(x)$. To extend the action of the ordinary exponential function $e^x$ from real values of $x$ to imaginary ones, let us cling to this property by insisting that it remain true if $k = i$, so that

$$\frac{d}{dt} e^{it} = i e^{it}.$$

We have used the letter $t$ instead of $x$ because we will now think of the variable as being *time*. We are used to thinking of the derivative of a real function as the slope of the tangent to the graph of the function, but how are we to understand the derivative in the above equation?

To make sense of this, imagine a particle moving along a curve in $\mathbb{C}$. See [1.7b]. The motion of the particle can be described *parametrically* by saying that at time $t$ its position is the complex number $Z(t)$. Next, recall from physics that the *velocity* $V(t)$ is the vector---now thought of as a complex number---whose length and direction are given by the instantaneous speed, and the instantaneous direction of motion (tangent to the trajectory), of the moving particle. The figure shows the movement $M$ of the particle between time $t$ and $t + \delta$, and this should make it clear that

$$\frac{d}{dt} Z(t) = \lim_{\delta \to 0} \frac{Z(t + \delta) - Z(t)}{\delta} = \lim_{\delta \to 0} \frac{M}{\delta} = V(t).$$

Thus, given a complex function $Z(t)$ of a real variable $t$, we can always visualize $Z$ as the position of a moving particle, and $\frac{dZ}{dt}$ as its velocity.

<!-- page 58 -->

![Geometric illustration of Euler's formula showing a circular trajectory, initial position = 1, initial velocity = i, position Z, and velocity V = iZ.](assets/page058_fig01.jpg)

*Geometric illustration of Euler's formula showing a circular trajectory, initial position = 1, initial velocity = i, position Z, and velocity V = iZ.*

[1.8] **First explanation of Euler's formula.** The orbit $Z(t) = e^{it}$ is characterized by the fact that its velocity $V = iZ$ (its position rotated by $\frac{\pi}{2}$). Thus, the particle must always move at right angles to its current position, and at unit speed. Therefore, after time $t = \theta$ it will have travelled distance $\theta$ round the unit circle, subtending angle $\theta$ at the origin, so $e^{i\theta} = \cos\theta + i\sin\theta$.

We can now use this idea to find the trajectory in the case $Z(t) = e^{it}$. See [1.8]. According to (1.11),

$$\text{velocity} = V = iZ = \text{position, rotated through a right angle.}$$

Since the initial position of the particle is $Z(0) = e^0 = 1$, its initial velocity is $i$, and so it is moving vertically upwards. A split second later the particle will have moved very slightly in this direction, and its *new* velocity will be at right angles to its *new* position vector. Continuing to construct the motion in this way, it is clear that the particle will travel round the unit circle.

Since we now know that $|Z(t)|$ remains equal to $1$ throughout the motion, it follows that the particle's speed $|V(t)|$ also remains equal to $1$. Thus after time $t = \theta$ the particle will have travelled a distance $\theta$ round the unit circle, and so the angle of $Z(\theta) = e^{i\theta}$ will be $\theta$. This is the geometric statement of Euler's formula.

### 1.2.3 Power Series Argument

For our second argument, we begin by re-expressing the defining property $\frac{d}{dx}f(x) = f(x)$ in terms of power series. Assuming that $f(x)$ can be expressed in the form $a_0 + a_1 x + a_2 x^2 + \dots$, a simple calculation shows that

$$e^x = f(x) = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \dots,$$

and further investigation shows that this series converges for all (real) values of $x$.

<!-- page 59 -->

![A diagram in the complex plane showing a spiral constructed from segments of lengths $1$, $\theta$, $\theta^2/2!$, $\theta^3/3!$, etc., corresponding to the terms of the power series for $e^{i\theta}$.](assets/page059_fig01.jpg)

*A diagram in the complex plane showing a spiral constructed from segments of lengths $1$, $\theta$, $\theta^2/2!$, $\theta^3/3!$, etc., corresponding to the terms of the power series for $e^{i\theta}$.*

**[1.9] Second explanation of Euler's formula.** *Imagine the terms of the horizontal power series for $e^\theta$ to be rods connected by hinges. Now wrap the series into the illustrated spiral, with each rod making a right angle with the one before it. The argument in the text confirms Euler's miraculous conclusion: the spiral ends at the point on the unit circle at angle $\theta$. So, imagining the rigid, vertical $i\theta$-rod transformed into flexible string, we may wrap it onto the unit circle, and its end will coincide with the end of the spiral!*

Putting x equal to a real value $\theta$, this infinite sum of horizontal real numbers is visualized in [1.9]. To make sense of $e^{i\theta}$, we now cling to the power series and put $\text{x} = i\theta$:

$$e^{i\theta} = 1 + i\theta + \frac{(i\theta)^2}{2!} + \frac{(i\theta)^3}{3!} + \cdots$$

As illustrated in [1.9], this series is just as meaningful as the series for $e^\theta$, but instead of the terms all having the same direction, here each term makes a right angle with the previous one, producing a kind of spiral.

This picture make it clear that the known convergence of the series for $e^\theta$ guarantees that the spiral series for $e^{i\theta}$ converges to a definite point in $\mathbb{C}$. However, it is certainly *not* clear that it will converge to the point on the unit circle at angle $\theta$. To see this, we split the spiral into its real and imaginary parts:

$$e^{i\theta} = \text{C}(\theta) + i\text{S}(\theta),$$

where

$$\text{C}(\theta) = 1 - \frac{\theta^2}{2!} + \frac{\theta^4}{4!} - \cdots, \quad \text{and} \quad \text{S}(\theta) = \theta - \frac{\theta^3}{3!} + \frac{\theta^5}{5!} - \cdots$$

At this point we could obtain Euler's formula by appealing to Taylor's Theorem, which shows that $\text{C}(\theta)$ and $\text{S}(\theta)$ are the power series for $\cos\theta$ and $\sin\theta$. However, we can also get the result by means of the following elementary argument that does not require Taylor's Theorem.

<!-- page 60 -->

We wish to show two things about $e^{i\theta} = C(\theta) + iS(\theta)$: (i) it has unit length, and (ii) it has angle $\theta$. To do this, first note that differentiation of the power series C and S yields

$$C' = -S \quad \text{and} \quad S' = C,$$

where a prime denotes differentiation with respect to $\theta$.

To establish (i), observe that

$$\frac{d}{d\theta} |e^{i\theta}|^2 = (C^2 + S^2)' = 2(CC' + SS') = 0,$$

which means that the length of $e^{i\theta}$ is independent of $\theta$. Since $e^{i0} = 1$, we deduce that $|e^{i\theta}| = 1$ for all $\theta$.

To establish (ii) we must show that $\Theta(\theta) = \theta$, where $\Theta(\theta)$ denotes the angle of $e^{i\theta}$, so that

$$\tan \Theta(\theta) = \frac{S(\theta)}{C(\theta)}.$$

Since we already know that $C^2 + S^2 = 1$, we find that the derivative of the LHS of the above equation is

$$[\tan \Theta(\theta)]' = (1 + \tan^2 \Theta) \Theta' = \left(1 + \frac{S^2}{C^2}\right)\Theta' = \frac{\Theta'}{C^2},$$

and that the derivative of the RHS is

$$\left[\frac{S}{C}\right]' = \frac{S'C - C'S}{C^2} = \frac{1}{C^2}.$$

Thus

$$\frac{d\Theta}{d\theta} = \Theta' = 1,$$

which implies that $\Theta(\theta) = \theta + \text{const}$. Taking the angle of $e^{i0} = 1$ to be $0$ [would it make any geometric difference if we took it to be $2\pi$?], we find that $\Theta = \theta$.

Although it is incidental to our purpose, note that we can now conclude (without Taylor's Theorem) that $C(\theta)$ and $S(\theta)$ are the power series of $\cos \theta$ and $\sin \theta$.

### 1.2.4 Sine and Cosine in Terms of Euler's Formula

A simple but important consequence of Euler's formula is that sine and cosine can be constructed from the exponential function. More precisely, inspection of [1.10] yields

$$e^{i\theta} + e^{-i\theta} = 2\cos \theta \quad \text{and} \quad e^{i\theta} - e^{-i\theta} = 2i\sin \theta,$$

or equivalently,

$$\cos \theta = \frac{e^{i\theta} + e^{-i\theta}}{2} \quad \text{and} \quad \sin \theta = \frac{e^{i\theta} - e^{-i\theta}}{2i}. \tag{1.12}$$

<!-- page 61 -->

![Two unit circles in the complex plane illustrating geometric addition and subtraction of vectors $e^{i\theta}$ and $e^{-i\theta}$, resulting in $2\cos\theta$ and $2i\sin\theta$ respectively.](assets/page061_fig01.jpg)

*Two unit circles in the complex plane illustrating geometric addition and subtraction of vectors $e^{i\theta}$ and $e^{-i\theta}$, resulting in $2\cos\theta$ and $2i\sin\theta$ respectively.*

$[1.10] \quad e^{i\theta} + e^{-i\theta} = 2\cos\theta \quad \text{and} \quad e^{i\theta} - e^{-i\theta} = 2i\sin\theta.$

## 1.3 Some Applications

### 1.3.1 Introduction

Often problems that do not appear to involve complex numbers are nevertheless solved most elegantly by viewing them through complex spectacles. In this section we will illustrate this point with a variety of examples taken from diverse areas of mathematics. Further examples may be found in the exercises at the end of the chapter.

The first example [trigonometry] merely illustrates the power of the concepts already developed, but the remaining examples develop important new ideas.

### 1.3.2 Trigonometry

All trigonometric identities may be viewed as arising from the rule for complex multiplication. In the following examples we will reduce clutter by using the following shorthand: $C \equiv \cos\theta, S \equiv \sin\theta$, and similarly, $c \equiv \cos\phi, s \equiv \sin\phi$.

To find an identity for $\cos(\theta + \phi)$, view it as a component of $e^{i(\theta + \phi)}$. See [1.11a]. Since
$$\begin{aligned}
\cos(\theta + \phi) + i\sin(\theta + \phi) &= e^{i(\theta + \phi)} \\
&= e^{i\theta}e^{i\phi} \\
&= (C + iS)(c + is) \\
&= [Cc - Ss] + i[Sc + Cs],
\end{aligned}$$
we obtain not only an identity for $\cos(\theta + \phi)$, but also one for $\sin(\theta + \phi)$:
$$\cos(\theta + \phi) = Cc - Ss \quad \text{and} \quad \sin(\theta + \phi) = Sc + Cs.$$
This illustrates another powerful feature of using complex numbers: every complex equation says two things at once.

<!-- page 62 -->

![Figure on page 62.](assets/page062_fig01.jpg)

*Figure on page 62.*

[1.11] **[a]** Trigonometric identities for $\cos(\theta + \phi)$ and $\sin(\theta + \phi)$ are easily obtained by taking the real and imaginary parts of $e^{i(\theta+\phi)} = e^{i\theta}e^{i\phi}$. **[b]** An identity for $\tan 3\theta$ in terms of $T = \tan \theta$ follows easily from the illustrated fact that $(1 + iT)^3$ has angle $3\theta$.

To simultaneously find identities for $\cos 3\theta$ and $\sin 3\theta$, consider $e^{i3\theta}$:

$$\cos 3\theta + i\sin 3\theta = e^{i3\theta} = (e^{i\theta})^3 = (C + iS)^3 = [C^3 - 3CS^2] + i[3C^2S - S^3]\,.$$

Using $C^2 + S^2 = 1$, these identities may be rewritten in the more familiar forms,

$$\cos 3\theta = 4C^3 - 3C \quad \text{and} \quad \sin 3\theta = -4S^3 + 3S\,.$$

We have just seen how to express trig functions of multiples of $\theta$ in terms of powers of trig functions of $\theta$, but we can also go in the opposite direction. For example, suppose we want an identity for $\cos^4 \theta$ in terms of multiples of $\theta$. Since $2\cos \theta = e^{i\theta} + e^{-i\theta}$,

$$
\begin{aligned}
2^4 \cos^4 \theta &= (e^{i\theta} + e^{-i\theta})^4 \\
&= (e^{i4\theta} + e^{-i4\theta}) + 4(e^{i2\theta} + e^{-i2\theta}) + 6 \\
&= 2\cos 4\theta + 8\cos 2\theta + 6 \\
\implies \cos^4 \theta &= \tfrac{1}{8}[\cos 4\theta + 4\cos 2\theta + 3]\,.
\end{aligned}
$$

Although Euler's formula is extremely convenient for doing such calculations, it is not essential: all we are really using is the equivalence of the geometric and symbolic forms of complex multiplication. To stress this point, let us do an example without Euler's formula.

To find an identity for $\tan 3\theta$ in terms of $T = \tan \theta$, consider $z = 1 + iT$. See [1.11b]. Since $z$ is at angle $\theta$, $z^3$ will be at angle $3\theta$, so $\tan 3\theta = \operatorname{Im}(z^3)/\operatorname{Re}(z^3)$. Thus,

$$z^3 = (1 + iT)^3 = (1 - 3T^2) + i(3T - T^3) \implies \tan 3\theta = \frac{3T - T^3}{1 - 3T^2}\,.$$

<!-- page 63 -->

![Geometric diagrams labeled a and b showing squares constructed on the sides of a quadrilateral and a triangle respectively, with labeled vertices and complex number vectors.](assets/page063_fig01.jpg)

*Geometric diagrams labeled [a] and [b] showing squares constructed on the sides of a quadrilateral and a triangle respectively, with labeled vertices and complex number vectors.*

**[1.12] A surprising property of quadrilaterals.** **[a]** If squares are constructed on the sides of a quadrilateral, the line-segments joining the centres of opposite squares are perpendicular and of equal length! *A short algebraic proof is made possible by taking the edges of the quadrilateral to be complex numbers that sum to zero.* **[b]** *An alternative geometric proof is based on the illustrated fact:* If squares are constructed on two sides of an arbitrary triangle, then the line-segments from their centres to the midpoint $\mathrm{m}$ of the remaining side are perpendicular and of equal length.

### 1.3.3 Geometry

We shall base our discussion of geometric applications on a single example. In [1.12a] we have constructed squares on the sides of an arbitrary quadrilateral. Let us prove what this picture strongly suggests: *the line-segments joining the centres of opposite squares are perpendicular and of equal length.* It would require a great deal of ingenuity to find a purely geometric proof of this surprising result, so instead of relying on our own intelligence, let us invoke the intelligence of the complex numbers!

Introducing a factor of 2 for convenience, let $2a, 2b, 2c$, and $2d$ represent complex numbers running along the edges of the quadrilateral. The only condition is that the quadrilateral close up, i.e.,

$$a + b + c + d = 0.$$

As illustrated, choose the origin of $\mathbb{C}$ to be at the vertex where $2a$ begins. To reach the centre $\mathrm{p}$ of the square constructed on that side, we go along $a$, then an equal distance at right angles to $a$. Thus, since $\mathrm{i}a$ is a rotated through a right angle, $\mathrm{p} = a + \mathrm{i}a = (1 + \mathrm{i})a$. Likewise,

$$\mathrm{q} = 2a + (1 + \mathrm{i})b, \quad \mathrm{r} = 2a + 2b + (1 + \mathrm{i})c, \quad \mathrm{s} = 2a + 2b + 2c + (1 + \mathrm{i})d.$$

<!-- page 64 -->

The complex numbers $A = s - q$ (from $q$ to $s$) and $B = r - p$ (from $p$ to $r$) are therefore given by

$$A = (b + 2c + d) + i(d - b) \quad \text{and} \quad B = (a + 2b + c) + i(c - a).$$

We wish to show that $A$ and $B$ are perpendicular and of equal length. These two statements can be combined into the single complex statement $B = iA$, which says that $B$ is $A$ rotated by $(\pi/2)$. To finish the proof, note that this is the same thing as $A + iB = 0$, the verification of which is a routine calculation:

$$A + iB = (a + b + c + d) + i(a + b + c + d) = 0.$$

As a first step towards a purely geometric explanation of the result in [1.12a], consider [1.12b]. Here squares have been constructed on two sides of an arbitrary triangle, and, as the picture suggests, the *line-segments from their centres to the midpoint $m$ of the remaining side are perpendicular and of equal length*. As is shown in Ex. 21, [1.12a] can be quickly deduced$^6$ from [1.12b]. The latter result can, of course, be proved in the same manner as above, but let us instead try to find a purely geometric argument.

To do so we will take an interesting detour, investigating translations and rotations of the plane in terms of complex functions. In reality, this "detour" is much more important than the geometric puzzle to which our results will be applied.

Let $\mathcal{T}_v$ denote a translation of the plane by $v$, so that a general point $z$ is mapped to $\mathcal{T}_v(z) = z + v$. See [1.13a], which also illustrates the effect of the translation on a triangle. The *inverse* of $\mathcal{T}_v$, written $\mathcal{T}_v^{-1}$, is the transformation that undoes it; more formally, $\mathcal{T}_v^{-1}$ is defined by $\mathcal{T}_v^{-1} \circ \mathcal{T}_v = \mathcal{E} = \mathcal{T}_v \circ \mathcal{T}_v^{-1}$, where $\mathcal{E}$ is the "do nothing" transformation (called the *identity*) that maps each point to itself: $\mathcal{E}(z) = z$. Clearly, $\mathcal{T}_v^{-1} = \mathcal{T}_{-v}$.

If we perform $\mathcal{T}_v$, followed by another translation $\mathcal{T}_w$, then the composite mapping $\mathcal{T}_w \circ \mathcal{T}_v$ of the plane is another translation:

$$\mathcal{T}_w \circ \mathcal{T}_v(z) = \mathcal{T}_w(z + v) = z + (w + v) = \mathcal{T}_{w+v}(z).$$

This gives us an interesting way of motivating addition itself. If we had introduced a complex number $v$ as being the translation $\mathcal{T}_v$, then we could have defined the "sum" of two complex numbers $\mathcal{T}_v$ and $\mathcal{T}_w$ to be the net effect of performing these translations in succession (in either order). Of course this would have been equivalent to the definition of addition that we actually gave.

Let $\mathcal{R}_a^\theta$ denote a rotation of the plane through angle $\theta$ about the point $a$. For example, $\mathcal{R}_a^\phi \circ \mathcal{R}_a^\theta = \mathcal{R}_a^{\theta+\phi}$, and $(\mathcal{R}_a^\theta)^{-1} = \mathcal{R}_a^{-\theta}$. As a first step towards expressing rotations as complex functions, note that (1.9) says that a rotation about the origin can be written as $\mathcal{R}_0^\theta(z) = e^{i\theta} z$.

$^6$ This approach is based on a paper of Finney (1970).

<!-- page 65 -->

![Diagram a showing the composition of translations represented by triangles and vectors. Diagram b showing the general rotation about point a.](assets/page065_fig01.jpg)

*Diagram [a] showing the composition of translations represented by triangles and vectors. Diagram [b] showing the general rotation about point a.*

**[1.13] Translations and rotations as complex functions. [a]** Composition of translations is equivalent to addition: $\mathcal{T}_w \circ \mathcal{T}_v(z) = \mathcal{T}_{w+v}(z)$. **[b]** The general rotation $\mathcal{R}_a^\theta$ can be performed by translating $a$ to $0$, rotating by $\theta$ about $0$, then translating $0$ back to $a$.

As illustrated in [1.13b], the general rotation $\mathcal{R}_a^\theta$ can be performed by translating $a$ to $0$, rotating $\theta$ about $0$, then translating $0$ back to $a$:

$$\mathcal{R}_a^\theta(z) = \left( \mathcal{T}_a \circ \mathcal{R}_0^\theta \circ \mathcal{T}_a^{-1} \right) (z) = e^{i\theta}(z - a) + a = e^{i\theta}z + k,$$

where $k = a(1 - e^{i\theta})$. Thus we find that a rotation about any point can instead be expressed as an equal rotation about the origin, followed by a translation: $\mathcal{R}_a^\theta = (\mathcal{T}_k \circ \mathcal{R}_0^\theta)$. Conversely, a rotation of $\alpha$ about the origin followed by a translation of $v$ can always be reduced to a single rotation:

$$\mathcal{T}_v \circ \mathcal{R}_0^\alpha = \mathcal{R}_c^\alpha, \quad \text{where} \quad c = v/(1 - e^{i\alpha}).$$

In the same way, you can easily check that if we perform the translation before the rotation, the net transformation can again be accomplished with a single rotation: $\mathcal{R}_0^\alpha \circ \mathcal{T}_v = \mathcal{R}_p^\alpha$. What is $p$?

The results just obtained are certainly not obvious geometrically [try them], and they serve to illustrate the power of thinking of translations and rotations as complex functions. As a further illustration, consider the net effect of performing two rotations about different points. Representing the rotations as complex functions, an easy calculation [exercise] yields

$$\left( \mathcal{R}_b^\phi \circ \mathcal{R}_a^\theta \right) (z) = e^{i(\theta + \phi)}z + v, \quad \text{where} \quad v = ae^{i\phi}(1 - e^{i\theta}) + b(1 - e^{i\phi}).$$

Unless $(\theta + \phi)$ is a multiple of $2\pi$, the previous paragraph therefore tells us that

$$\mathcal{R}_b^\phi \circ \mathcal{R}_a^\theta = \mathcal{R}_c^{(\theta+\phi)}, \quad \text{where} \quad c = \frac{v}{1 - e^{i(\theta+\phi)}} = \frac{ae^{i\phi}(1 - e^{i\theta}) + b(1 - e^{i\phi})}{1 - e^{i(\theta+\phi)}}.$$

[What should $c$ equal if $b = a$ or $\phi = 0$? Check the formula.] This result is illustrated in [1.14a]. Later we shall find a purely geometric explanation of this result, and, in the process, a very simple geometric construction of the point $c$ given by the complicated formula above.

<!-- page 66 -->

![Geometric diagrams illustrating the composition of rotations labeled a and b. Diagram a shows points a, b, c, z with angles $\theta, \phi$, and $\theta + \phi$. Diagram b shows points a, b, z, and $\mathcal{R}_a^\pi(z)$ with angles $\pi$, $b-a$, and $2(b-a)$.](assets/page066_fig01.jpg)

*Geometric diagrams illustrating the composition of rotations labeled [a] and [b]. Diagram [a] shows points a, b, c, z with angles $\theta, \phi$, and $\theta + \phi$. Diagram [b] shows points a, b, z, and $\mathcal{R}_a^\pi(z)$ with angles $\pi$, $b-a$, and $2(b-a)$.*

[1.14] **Composition of rotations.** [a] In general, two successive rotations (of $\theta$ and $\phi$) about different points ($a$ and $b$) are equivalent to a single rotation of $(\theta + \phi)$ about a special point $c$. [b] But if $(\theta + \phi) = 2\pi$ then the net result is instead a translation, as can easily be seen here in the special case $\theta = \phi = \pi$.

If, on the other hand, $(\theta + \phi)$ is a multiple of $2\pi$, then $e^{i(\theta + \phi)} = 1$, and

$$\mathcal{R}_b^\phi \circ \mathcal{R}_a^\theta = \mathcal{T}_\nu, \quad \text{where} \quad \nu = (1 - e^{i\phi})(b - a).$$

For example, putting $\theta = \phi = \pi$, this predicts that $\mathcal{R}_b^\pi \circ \mathcal{R}_a^\pi = \mathcal{T}_{2(b-a)}$ is a translation by twice the complex number connecting the first centre of rotation to the second. That this is indeed true can be deduced directly from [1.14b].

The above result on the composition of two rotations implies [exercise] the following:

> Let $M = \mathcal{R}_{a_n}^{\theta_n} \circ \cdots \circ \mathcal{R}_{a_2}^{\theta_2} \circ \mathcal{R}_{a_1}^{\theta_1}$ be the composition of $n$ rotations, and let $\Theta = \theta_1 + \theta_2 + \cdots + \theta_n$ be the total amount of rotation. In general, $M = \mathcal{R}_c^\Theta$ (for some $c$), but if $\Theta$ is a multiple of $2\pi$ then $M = \mathcal{T}_\nu$, for some $\nu$.

Returning to our original problem, we can now give an elegant geometric explanation of the result in [1.12b]. Referring to [1.15a], let $M = \mathcal{R}_m^{\pi/2} \circ \mathcal{R}_p^{(\pi/2)} \circ \mathcal{R}_s^{(\pi/2)}$. According to the result just obtained, $M$ is a translation. To find out what translation, we need only discover the effect of $M$ on a single point. Clearly, $M(k) = k$, so $M$ is the zero translation, i.e., the identity transformation $\mathcal{E}$. Thus

$$\mathcal{R}_p^{(\pi/2)} \circ \mathcal{R}_s^{(\pi/2)} = (\mathcal{R}_m^\pi)^{-1} \circ M = \mathcal{R}_m^\pi.$$

If we define $s' = \mathcal{R}_m^\pi (s)$ then $m$ is the midpoint of $ss'$. But, on the other hand,

$$s' = \left(\mathcal{R}_p^{(\pi/2)} \circ \mathcal{R}_s^{(\pi/2)}\right)(s) = \mathcal{R}_p^{(\pi/2)}(s).$$

Thus the triangle $sps'$ is isosceles and has a right angle at $p$, so $\text{sm}$ and $\text{pm}$ are perpendicular and of equal length. Done.

<!-- page 67 -->

![Geometric diagram labeled a showing two intersecting planes with points $p$, $m$, $k$, $s$, and $s'$; Geometric diagram labeled b showing a spiral curve starting from 1 with a point $Z(t) = e^{at} e^{ibt}$ and an inner loop with $e^{ibt}$](assets/page067_fig01.jpg)

*Geometric diagram labeled [a] showing two intersecting planes with points $p$, $m$, $k$, $s$, and $s'$; Geometric diagram labeled [b] showing a spiral curve starting from 1 with a point $Z(t) = e^{at} e^{ibt}$ and an inner loop with $e^{ibt}$*

**[1.15] [a]** The total angle of rotation of $\mathcal{M} = R_m^{\pi} \circ R_p^{(\pi/2)} \circ R_s^{(\pi/2)}$ is $2\pi$, so it is a translation. But we see that $\mathcal{M}(k) = k$, so the translation vanishes—$\mathcal{M}$ is the identity. It follows [see text] that $\overline{sm}$ and $\overline{pm}$ are perpendicular and of equal length. **[b]** The orbit $Z(t) = e^{at} e^{ibt}$ is a spiral: as $e^{ibt}$ rotates round the unit circle with angular speed $b$, it is stretched by the rapidly increasing factor $e^{at}$.

### 1.3.4 Calculus

For our calculus example, consider the problem of finding the $100^{\text{th}}$ derivative of $e^x \sin x$. More generally, we will show how complex numbers may be used to find the $n^{\text{th}}$ derivative of $e^{ax} \sin bx$.

In discussing Euler's formula we saw that $e^{it}$ may be thought of as the location at time $t$ of a particle travelling around the unit circle at unit speed. In the same way, $e^{ibt}$ may be thought of as a unit complex number rotating about the origin with (angular) speed $b$. If we stretch this unit complex number by $e^{at}$ as it turns, then its tip describes the motion of a particle that is spiralling away from the origin. See [1.15b].

The relevance of this to the opening problem is that the location of the particle at time $t$ is

$$Z(t) = e^{at}e^{ibt} = e^{at}\cos bt + i\,e^{at}\sin bt.$$

Thus the derivative of $e^{at}\sin bt$ is simply the vertical (imaginary) component of the velocity $V$ of $Z$.

We could find $V$ simply by differentiating the components of $Z$ in the above expression, but we shall instead use this example to introduce the geometric approach that will be used throughout this book. In [1.16], consider the movement $M = Z(t+\delta) - Z(t)$ of the particle between time $t$ and $(t+\delta)$.

Recall that $V$ is defined to be the limit of $(M/\delta)$ as $\delta$ tends to zero. Thus $V$ and $(M/\delta)$ are very nearly equal if $\delta$ is very small. This suggests two intuitive ways of

<!-- page 68 -->

![Geometric evaluation of the velocity on a spiral curve with labeled points and vectors such as $V$, $M$, $A$, $B$, $Z(t) = e^{at}e^{ibt}$, $a+ib$, and $1$.](assets/page068_fig01.jpg)

*Geometric evaluation of the velocity on a spiral curve with labeled points and vectors such as $V$, $M$, $A$, $B$, $Z(t) = e^{at}e^{ibt}$, $a+ib$, and $1$.*

**[1.16] Geometric evaluation of the velocity:** $V\delta \asymp M \asymp A + B \asymp e^{ibt}|Z|a\delta + ie^{ibt}|Z|b\delta$, so $V = (a+ib)Z$.

speaking, both of which will be used in this book: (i) we shall say that "$V = (M/\delta)$ when $\delta$ is *infinitesimal*" or (ii) that "$V$ and $(M/\delta)$ are *ultimately equal*" (as $\delta$ tends to zero).

As explained in the new Preface to this *25th Anniversary Edition*, both the concept and the language of *ultimate equality* were introduced by Newton in his great *Principia* of 1687, which is filled with inspired geometrical constructions, *not* tedious calculus computations. Sadly, although it was the mathematical engine that propelled his extraordinary discoveries, Newton chose to emulate the expository style of the ancient Greek geometers, writing out his proofs in *words*: he did not introduce any *symbol* to represent his critical concept of ultimate equality. We, however, shall employ the symbol "$\asymp$" to denote Newton's concept, enabling us to write, for example, $V \asymp (M/\delta)$.

We stress that here the words "ultimately equal" and "infinitesimal" are being used in definite, technical senses; in particular, "infinitesimal" does not refer to some mystical, infinitely small quantity.$^7$ More precisely, following Newton's lead

$^7$ For more on this distinction, see the discussion in Chandrasekhar (1995).

<!-- page 69 -->

in the *Principia*, if two quantities X and Y depend on a third quantity $\delta$, then we shall employ the following language and notation:

$$\lim_{\delta \to 0} \frac{X}{Y} = 1 \iff \text{"}X = Y \text{ for infinitesimal } \delta\text{"}.$$
$$\iff \text{"}X \text{ and } Y \text{ are \emph{ultimately equal} (as } \delta \text{ tends to zero)}\text{"}.$$
$$\iff X \asymp Y.$$

It follows from the basic theorems on limits that Newton's concept of "ultimate equality" is [exercise] an *equivalence relation*, and that it also inherits other properties of ordinary equality. For example, since V and $(M/\delta)$ are ultimately equal, so are $V\delta$ and M:

$$V \asymp \frac{M}{\delta} \iff V\delta \asymp M.$$

We now return to the problem of finding the velocity of the spiralling particle. As illustrated in [1.16], draw rays from 0 through $Z(t)$ and $Z(t + \delta)$, together with circular arcs (centred at 0) through those points. Now let A and B be the complex numbers connecting $Z(t)$ to the illustrated intersection points of these rays and arcs. If $\delta$ is infinitesimal, then B is at right angles to A and Z, and $M = A + B$.

Let us find the ultimate lengths of A and B. During the time interval $\delta$, the angle of Z increases by $b\delta$, so the two rays cut off an arc of length $b\delta$ on the unit circle, and an arc of length $|Z|b\delta$ on the circle through Z. Thus $|B|$ is ultimately equal to $|Z|b\delta$. Next, note that $|A|$ is the increase in $|Z(t)|$ occurring in the time interval $\delta$. Thus, since

$$\frac{\text{d}}{\text{d}t} |Z(t)| = \frac{\text{d}}{\text{d}t} e^{at} = a|Z|,$$

$|A|$ is ultimately equal to $|Z|a\delta$.

The shaded triangle at Z is therefore ultimately similar to the shaded right triangle with hypotenuse $a + ib$. Rotating the latter triangle by the angle of Z, you should now be able to see that if $\delta$ is infinitesimal then

$$M = (a + ib) \text{ rotated by the angle of } Z, \text{ and expanded by } |Z|\,\delta$$
$$= (a + ib)Z\delta$$
$$\implies V = \frac{\text{d}}{\text{d}t} Z = (a + ib)Z. \tag{1.13}$$

Thus all rays from the origin cut the spiral at the same angle [the angle of $(a + ib)$], and the speed of the particle is proportional to its distance from the origin.

Note that although we have not yet given meaning to $e^z$ (where $z$ is a general complex number), it is certainly tempting to write $Z(t) = e^{at}e^{ibt} = e^{(a+ib)t}$. This makes the result (1.13) look very natural. Conversely, this suggests that we should define $e^z = e^{(x+iy)}$ to be $e^x e^{iy}$; another justification for this step will emerge in the next chapter.

<!-- page 70 -->

Using (1.13), it is now easy to take further derivatives. For example, the acceleration of the particle is

$$\frac{\mathrm{d}^2}{\mathrm{d}t^2} Z = \frac{\mathrm{d}}{\mathrm{d}t} V = (a + \mathrm{i}b)^2 Z = (a + \mathrm{i}b) V.$$

Continuing in this way, each new derivative is obtained by multiplying the previous one by $(a + \mathrm{i}b)$. [Try sketching these successive derivatives in [1.16].] Writing $(a + \mathrm{i}b) = R \mathrm{e}^{\mathrm{i}\phi}$, where $R = \sqrt{a^2 + b^2}$ and $\phi$ is the appropriate value of $\tan^{-1}(b/a)$, we therefore find that

$$\frac{\mathrm{d}^n}{\mathrm{d}t^n} Z = (a + \mathrm{i}b)^n Z = R^n \mathrm{e}^{\mathrm{i}n\phi} \mathrm{e}^{at} \mathrm{e}^{\mathrm{i}bt} = R^n \mathrm{e}^{at} \mathrm{e}^{\mathrm{i}(bt+n\phi)}.$$

Thus

$$\frac{\mathrm{d}^n}{\mathrm{d}t^n} \left[ \mathrm{e}^{at} \sin bt \right] = (a^2 + b^2)^{\frac{n}{2}} \mathrm{e}^{at} \sin \left[ bt + n \tan^{-1}(b/a) \right]. \tag{1.14}$$

### 1.3.5 Algebra

In the final year of his life (1716) Roger Cotes made a remarkable discovery that enabled him (in principle) to evaluate the family of integrals,

$$\int \frac{\mathrm{dx}}{x^n - 1},$$

where $n = 1, 2, 3, \dots$. To see the connection with algebra, consider the case $n=2$. The key observations are that the denominator $(x^2 - 1)$ can be factorized into $(x - 1)(x + 1)$, and that the integrand can then be split into partial fractions:

$$\int \frac{\mathrm{dx}}{x^2 - 1} = \frac{1}{2} \int \left[ \frac{1}{x - 1} - \frac{1}{x + 1} \right] \mathrm{dx} = \frac{1}{2} \ln \left[ \frac{x - 1}{x + 1} \right].$$

As we shall see, for higher values of $n$ one cannot completely factorize $(x^n - 1)$ into linear factors without employing complex numbers—a scarce and dubious commodity in 1716! However, Cotes was aware that if he could break down $(x^n - 1)$ into real linear and quadratic factors, then he would be able to evaluate the integral. Here, a "real quadratic" refers to a quadratic whose coefficients are all real numbers.

For example, $(x^4 - 1)$ can be broken down into $(x - 1)(x + 1)(x^2 + 1)$, yielding a partial fraction expression of the form

$$\frac{1}{x^4 - 1} = \frac{A}{x - 1} + \frac{B}{x + 1} + \frac{Cx}{x^2 + 1} + \frac{D}{x^2 + 1},$$

and hence an integral that can be evaluated in terms of $\ln$ and $\tan^{-1}$. More generally, even if the factorization involves more complicated quadratics than $(x^2 + 1)$, it is easy to show that only $\ln$ and $\tan^{-1}$ are needed to evaluate the resulting integrals.

<!-- page 71 -->

In order to set Cotes' work on $(x^n - 1)$ in a wider context, we shall investigate the general connection between the roots of a polynomial and its factorization. This connection can be explained by considering the geometric series,

$$G_{m-1} = c^{m-1} + c^{m-2}z + c^{m-3}z^2 + \cdots + cz^{m-2} + z^{m-1},$$

in which $c$ and $z$ are complex. Just as in real algebra, this series may be summed by noting that $z G_{m-1}$ and $c G_{m-1}$ contain almost the same terms—try an example, say $m = 4$, if you have trouble seeing this. Subtracting these two expressions yields

$$(z - c) G_{m-1} = z^m - c^m, \tag{1.15}$$

and thus

$$G_{m-1} = \frac{z^m - c^m}{z - c}.$$

If we think of $c$ as fixed and $z$ as variable, then $(z^m - c^m)$ is an $m^{\text{th}}$-degree polynomial in $z$, and $z = c$ is a root. The result (1.15) says that this $m^{\text{th}}$-degree polynomial can be factored into the product of the linear term $(z - c)$ and the $(m - 1)^{\text{th}}$-degree polynomial $G_{m-1}$.

In 1637 Descartes published an important generalization of this result. Let $P_n(z)$ denote a general polynomial of degree $n$:

$$P_n(z) = z^n + Az^{n-1} + \cdots + Dz + E,$$

where the coefficients $A, \dots, E$ may be complex. Since (1.15) implies

$$P_n(z) - P_n(c) = (z - c)\left[G_{n-1} + AG_{n-2} + \cdots + D\right],$$

we obtain *Descartes' Factor Theorem* linking the existence of roots to factorizability:

*If $c$ is a solution of $P_n(z) = 0$ then $P_n(z) = (z - c) P_{n-1}$, where $P_{n-1}$ is of degree $(n - 1)$.*

If we could in turn find a root $c'$ of $P_{n-1}$, then the same reasoning would yield $P_n = (z - c)(z - c') P_{n-2}$. Continuing in this way, Descartes' theorem therefore holds out the promise of factoring $P_n$ into precisely $n$ linear factors:

$$P_n(z) = (z - c_1)(z - c_2) \cdots (z - c_n). \tag{1.16}$$

If we do not acknowledge the existence of complex roots (as in the early $18^{\text{th}}$ century) then this factorization will be possible in some cases (e.g., $z^2 - 1$), and impossible in others (e.g., $z^2 + 1$). But, in splendid contrast to this, if one admits complex numbers then it can be shown that $P_n$ *always has $n$ roots in $\mathbb{C}$, and the factorization (1.16) is always possible*. This is called the *Fundamental Theorem of Algebra*, and we shall explain its truth in Chapter 7.

Each factor $(z - c_k)$ in (1.16) represents a complex number connecting the root $c_k$ to the variable point $z$. Figure [1.17a] illustrates this for a general cubic polynomial.

<!-- page 72 -->

![Geometric diagram for polynomial evaluation with points z, R1, R2, R3, P3(z) and angles phi_1, phi_2, phi_3; Geometric diagram for x^n - 1 factorization showing a circle, point O, C1, C2, P, and distances x+1, x-1, 1, x](assets/page072_fig01.jpg)

*Geometric diagram for polynomial evaluation with points z, R1, R2, R3, P3(z) and angles phi_1, phi_2, phi_3; Geometric diagram for x^n - 1 factorization showing a circle, point O, C1, C2, P, and distances x+1, x-1, 1, x*

**[1.17] Geometric evaluation of polynomials.** **[a]** If the roots of polynomial $P$ are known, then its value at $z$ can easily be visualized: Connect the roots to $z$, then add the angles and multiply the lengths to obtain the direction and length of $P(z)$. **[b]** First example of Cotes's geometrical factorization of $x^n - 1$: Here, $x^2 - 1 = \mathrm{PC}_1 \cdot \mathrm{PC}_2$.

Writing each of these complex numbers in the form $R_k e^{i\phi_k}$, (1.16) takes the more vivid form

$$P_n(z) = R_1 R_2 \cdots R_n \, e^{i(\phi_1 + \phi_2 + \cdots + \phi_n)}.$$

Although the Fundamental Theorem of Algebra was not available to Cotes, let us see how it guarantees that he would succeed in his quest to decompose $x^n - 1$ into real linear and quadratic factors. Cotes' polynomial has real coefficients, and, quite generally, we can show that

*If a polynomial has real coefficients then its complex roots occur in complex conjugate pairs, and it can be factored into real linear and quadratic factors.*

For if the coefficients $A, \dots, E$ of $P_n(z)$ are all real then $P_n(c) = 0$ implies [exercise] $P_n(\bar{c}) = 0$, and the factorization (1.16) contains

$$(z - c)(z - \bar{c}) = z^2 - (c + \bar{c})z + c\bar{c} = z^2 - 2\operatorname{Re}(c) z + |c|^2,$$

which is a real quadratic.

Let us now discuss how Cotes was able to factorize $x^n - 1$ into real linear and quadratic factors by appealing to the geometry of the regular $n$-gon. [An "$n$-gon" is an $n$-sided polygon.] To appreciate the following, place yourself in his $18^{\text{th}}$ century shoes and forget all you have just learnt concerning the Fundamental Theorem of Algebra; even forget about complex numbers and the complex plane!

For the first few values of $n$, the desired factorizations of $U_n(x) = x^n - 1$ are not too hard to find:

$$
\begin{aligned}
U_2(x) &= (x - 1)(x + 1), && (1.17) \\
U_3(x) &= (x - 1)(x^2 + x + 1), && (1.18)
\end{aligned}
$$

