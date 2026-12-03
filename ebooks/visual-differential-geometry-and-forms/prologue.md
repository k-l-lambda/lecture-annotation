<!-- page 18 -->

# Prologue

## *The Faustian Offer*

> Algebra is the offer made by the devil to the mathematician. The devil says: *“I will give you this powerful machine, and it will answer any question you like. All you need to do is give me your soul: give up geometry and you will have this marvellous machine.”* ... the danger to our soul is there, because when you pass over into algebraic calculation, essentially you stop thinking: you stop thinking geometrically, you stop thinking about the meaning.
>
> Sir Michael Atiyah[^1]

*“Differential Geometry”* contains the word *“Geometry.”*

A tautology? Well, the undergraduate who first opens up the assigned textbook on the subject may care to disagree! In place of geometry, our hapless student is instead confronted with a profusion of *formulas*, and their proofs consist of lengthy and opaque *computations*. Adding insult to injury, these computations are frequently ugly, involving a “debauch of indices”[^2]—a phrase coined by Élie Cartan (one of the principal heroes of our drama) in 1928. If the student is honest and brave, the professor may be forced to confront an embarrassingly blunt question: “Where has the geometry gone?!”

Now, truth be told, most modern texts do in fact contain many pictures, usually of computer-generated curves and surfaces. But, with few exceptions, these pictures are of specific, concrete examples, which merely illustrate theorems whose proofs rest entirely upon symbolic manipulation. In and of themselves, these pictures explain nothing!

The present book has two distinct and equally ambitious objectives, the first of which is the subject of the first four Acts—to put the “Geometry” back into introductory “Differential Geometry.” The 235 hand-drawn diagrams contained in the pages that follow are qualitatively and fundamentally of a different character than mere computer-generated examples. They are the conceptual fruits of many years of intermittent but intense effort—they are the visual embodiment of intuitive geometric explanations of stunning geometric facts.

The words I wrote in the Preface to VCA[^3] apply equally well now: “A significant proportion of the geometric observations and arguments contained in this book are, to the best of my knowledge, new. I have not drawn attention to this in the text itself as this would have served no useful purpose: students don’t need to know, and experts will know without being told. However, in cases where an idea is clearly unusual but I am aware of it having been published by someone else, I have tried to give credit where credit is due.” In addition, I have attributed exercises that appear to be original, but that are not of my making.

On a personal note (but with a serious mathematical point to follow), the roots of the present endeavour can be traced back decades, to my youth. The story amounts to a tale of two books.

[^1]: Mathematics in the 20th Century (Shenitzer & Stillwell, 2002, p. 6).

[^2]: The full quotation begins to reveal Cartan’s heroic stature: “The utility of the absolute differential calculus of Ricci and Levi-Civita must be tempered by an avoidance of excessively formal calculations, where the debauch of indices disguises an often very simple geometric reality. It is this reality that I have sought to reveal.” (From the preface to Cartan 1928.)

[^3]: Given the frequency with which I shall have occasion to refer back to my first book, Visual Complex Analysis: 25th Anniversary Edition (Needham 2023), I shall adopt the compact conceit of referring to it simply as VCA.

<!-- page 19 -->

The first book ignited my profound fascination with Differential Geometry and with Einstein’s General Theory of Relativity. Perhaps the experience was so intense because it was my first love; I was 19 years old. One day, at the end of my first year of studying physics at Merton College, Oxford, I stumbled upon a colossal black book in the bowels of Blackwell’s bookshop. Though I did not know it then, the 1,217-page tome was euphemistically referred to by relativity theorists as “The Bible.” Perhaps it is appropriate, then, that this remarkable work altered the entire course of my life. Had I not read Gravitation (Misner, Thorne, and Wheeler 1973), I would never have had the opportunity[^4] to study under (and become lifelong friends with) Roger Penrose, who in turn fundamentally transformed my understanding of mathematics and of physics.

In the summer of 1982, having been intrigued by the mathematical glimpses contained in Westfall’s (1980) excellent biography of Newton, I made an intense study of Newton’s (1687) masterpiece, *Philosophiæ Naturalis Principia Mathematica*, usually referred to simply as the *Principia*. This was the second book that fundamentally altered my life. While V. I. Arnol’d[^5] and S. Chandrasekhar (1995) sought to lay bare the remarkable nature of Newton’s results in the *Principia*, the present book instead arose out of a fascination with Newton’s *methods*.

As we have discussed elsewhere,[^6] Newtonian scholars have painstakingly dismantled the pernicious myth[^7] that the results in the 1687 *Principia* were first derived by Newton using his original 1665 version of the calculus, and only later recast into the geometrical form that we find in the finished work.

Instead, it is now understood that by the mid-1670s, having studied Apollonius, Pappus, and Huygens, in particular, the mature Newton became disenchanted with the form in which he had originally discovered the calculus in his youth—which is different again from the Leibnizian form we all learn in college today—and had instead embraced purely geometrical methods.

Thus it came to pass that by the 1680s Newton’s algebraic infatuation with power series gave way to a new form of calculus—what he called the “synthetic method of fluxions”[^8]—in which the geometry of the Ancients was transmogrified and reanimated by its application to shrinking geometrical figures in their moment of vanishing. This is the potent but nonalgorithmic form of calculus that we find in full flower in his great *Principia* of 1687.

Just as I did in VCA, I now wish to take full advantage of Newton’s approach throughout this book. Let me therefore immediately spell it out, and in significantly greater detail than I did in VCA, in the vain hope that this second book may inspire more mathematicians and physicists to adopt Newton’s intuitive (yet rigorous[^9]) methods than did my first.

If two quantities $A$ and $B$ depend on a small quantity $\varepsilon$, and their ratio approaches unity as $\varepsilon$ approaches zero, then we shall avoid the more cumbersome language of limits by following Newton’s precedent in the *Principia*, saying simply that, “$A$ is ultimately equal to $B$.” Also, as we did in earlier works (Needham 1993, 2014), we shall employ the symbol $\simeq$ to denote this concept of ultimate equality.[^10] In short,

$$\text{“$A$ is ultimately equal to $B$”} \quad \Longleftrightarrow \quad A \simeq B \quad \Longleftrightarrow \quad \lim_{\varepsilon \to 0}\frac{A}{B} = 1.$$

[^4]: Years later I was privileged to meet with Wheeler several times, and to correspond with him, so I was finally able to thank him directly for the impact that his *Gravitation* had had upon my life.

[^5]: See Arnol’d and Vasil’ev (1991); Arnol’d (1990).

[^6]: See Needham (1993), the Preface to VCA, and Needham (2014).

[^7]: Sadly, this myth originated with Newton himself, in the heat of his bitter priority battle with Leibniz over the discovery of the calculus. See Arnol’d (1990), Bloye and Huggett (2011), de Gandt (1995), Guicciardini (1999), Newton (1687, p. 123), and Westfall (1980).

[^8]: See Guicciardini (2009, Ch. 9).

[^9]: Fine print to follow!

[^10]: This notation was subsequently adopted by the Nobel physicist, Subrahmanyan Chandrasekhar (see Chandrasekhar 1995, p. 44).

<!-- page 20 -->

It follows [exercise] from the theorems on limits that ultimate equality is an equivalence relation, and that it also inherits additional properties of ordinary equality, e.g., $X \simeq Y \ \&\ P \simeq Q \Rightarrow X \cdot P \simeq Y \cdot Q$, and $A \simeq B \cdot C \Leftrightarrow (A/B) \simeq C$.

Before we begin to apply this idea in earnest, we also note that the jurisdiction of ultimate equality can be extended naturally to things other than numbers, enabling one to say, for example, that two triangles are “ultimately similar,” meaning that their angles are ultimately equal.

Having grasped Newton’s method, I immediately tried my own hand at using it to simplify my teaching of introductory calculus, only later realizing how I might apply it to Complex Analysis (in VCA), and now to Differential Geometry. Though I might choose any number of simple, illustrative examples (see Needham 1993 for more), I will reuse the specific one I gave in the preface to VCA, and for one simple reason: *this* time I will use the “≃”-notation to *present the argument rigorously*, whereas in VCA I did not. Indeed, this example may be viewed as a recipe for transforming most of VCA’s “explanations” into “proofs,”[^11] merely by sprinkling on the requisite ≃s.

Let us show that if $T = \tan\theta$, then $\frac{dT}{d\theta} = 1 + T^2$. See figure below. If we increase $\theta$ by a small (ultimately vanishing) amount $\delta\theta$, then $T$ will increase by the length of the vertical hypotenuse $\delta T$ of the small triangle, in which the other two sides of this triangle have been constructed to lie in the directions $(\theta + \delta\theta)$ and $(\theta + \frac{\pi}{2})$, as illustrated. To obtain the result, we first observe that in the limit that $\delta\theta$ vanishes, the small triangle with hypotenuse $\delta T$ is ultimately similar to the large triangle with hypotenuse $L$, because $\psi \simeq \frac{\pi}{2}$. Next, as we see in the magnifying glass, the side $\delta s$ adjacent to $\theta$ in the small triangle is ultimately equal to the illustrated arc of the circle with radius $L$, so $\delta s \simeq L\,\delta\theta$. Thus,

$$\frac{dT}{L\,d\theta} \simeq \frac{\delta T}{L\,\delta\theta} \simeq \frac{\delta T}{\delta s}\cdot\frac{L}{1} \quad \Longrightarrow \quad \frac{dT}{d\theta} = L^2 = 1 + T^2.$$

*[Figure: A right triangle with base 1, vertical side $T$ and angle $\theta$; at its apex a small increment triangle with vertical side $\delta T$, side $\delta s$ adjacent to $\theta$, and angle $\psi$; a magnifying glass enlarges the increment triangle and shows the circular arc $L\,\delta\theta$ of radius $L$ that is ultimately equal to $\delta s$.]*

So far as I know, Newton never wrote down this specific example, but compare the illuminating directness of his *style*[^12] of geometrical reasoning with the unilluminating computations we teach our students today, more than three centuries later! As Newton himself put it,[^13] the geometric method is to be preferred by virtue of the “clarity and brevity of the reasoning involved and because of the simplicity of the conclusions and the illustrations required.” Indeed, Newton went even further, resolving that only the synthetic method was “worthy of public utterance.”

[^11]: I was already using the ≃ notation (both privately and in print) at the time of writing VCA, and, in hindsight, it was a mistake that I did not employ it in that work; this led some to suppose that the arguments presented in VCA were less rigorous than they actually were (and remain).

[^12]: The best ambassador for Newton’s approach will be you yourself. We therefore suggest that you immediately try your own hand at Newtonian reasoning, by doing Exercises 1, 2, 3, and 4, on page 24.

[^13]: See Guicciardini (2009, p. 231).

<!-- page 21 -->

Newton himself did not employ any symbol to represent his concept of “ultimate equality.” Instead, his devotion to the geometrical method of the Ancients spilled over into emulating their mode of expression, causing him to write out the words “ultimately have the ratio of equality,” every single time the concept was invoked in a proof. As Newton (1687, p. 124) explained, the *Principia* is “written in words at length in the manner of the Ancients.” Even when Newton claimed that two ratios were ultimately equal, he insisted on expressing each ratio in words. As a result, I myself was quite unable to follow Newton’s reasoning without first transcribing and summarizing each of his paragraphs into “modern” form (which was in fact already quite common in 1687). Indeed, back in 1982, this was the catalyst for my private introduction and use of the symbol, ≃.

It is my view that Newton’s choice not to introduce a symbol for “ultimate equality” was a tragically consequential error for the development of mathematics. As Leibniz’s symbolic calculus swept the world, Newton’s more penetrating geometrical method fell by the wayside. In the intervening centuries only a handful of people ever sought to repair this damage and revive Newton’s approach, the most notable and distinguished recent champion having been V. I. Arnol’d[^14] (1937–2010).

Had Newton shed the trappings of this ancient mode of exposition and instead employed some symbol (any symbol!) in place of the words “ultimately equal,” his dense, paragraph-length proofs in the *Principia* might have been reduced to a few succinct lines, and his mode of thought might still be widely employed today. Both VCA and this book are attempts to demonstrate, very concretely, the continuing relevance and vitality of Newton’s geometrical approach, in areas of mathematics whose discovery lay a century in the future at the time of his death in 1727.

Allow me to insert some fine print concerning my use of the words “rigour” and “proof.” Yes, my explicit use of Newtonian ultimate equalities in this work represents a quantum jump in rigour, as compared to my exposition in VCA, but there will be some mathematicians who will object (with justification!) that even this increase in rigour is insufficient, and that none of the “proofs” in this work are worthy of that title, including the one just given: I did not actually prove that the side of the triangle is ultimately equal to the arc of the circle.

I can offer no logical defence, but will merely repeat the words I wrote in the Preface of VCA, more than two decades ago: “My book will no doubt be flawed in many ways of which I am not yet aware, but there is one ‘sin’ that I have intentionally committed, and for which I shall not repent: many of the arguments are not rigorous, at least as they stand. This is a serious crime if one believes that our mathematical theories are merely elaborate mental constructs, precariously hoisted aloft. Then rigour becomes the nerve-racking balancing act that prevents the entire structure from crashing down around us. But suppose one believes, as I do, that our mathematical theories are attempting to capture aspects of a robust Platonic world that is not of our making. I would then contend that an initial lack of rigour is a small price to pay if it allows the reader to see into this world more directly and pleasurably than would otherwise be possible.” So, to preemptively address my critics, let me therefore concede, from the outset, that when I claim that an assertion is “proved,” it may be read as, “proved beyond a reasonable doubt”![^15]

Separate and apart from the issue of rigour is the sad fact that in rethinking so much classical mathematics I have almost certainly made mistakes: The blame for all such errors is mine, and mine alone. But please do not blame my geometrical tools for such poor craftsmanship—I am equally capable of making mistakes when performing symbolic computations! Corrections will be received with gratitude at VDGF.correction@gmail.com.

The book can be fully understood without giving a second thought to the complete arc of the unfolding drama, told as it is in five Acts. That said, I think that plot matters, and that the book’s unorthodox structure and title are fitting, for the following reasons. First, I have sought

[^14]: See, for example, Arnol’d (1990).

[^15]: Upon reading these words, a strongly supportive member of the Editorial Board of Princeton University Press suggested to my editor that in place of “Q.E.D.,” I conclude each of my proofs with the letters, “P.B.R.D.”!

<!-- page 22 -->

to present the ideas as dramatically as I myself see them, not only in terms of their historical development,[^16] but also (more importantly) in terms of the cascading, interconnected flow of the ideas themselves, and their startling implications for the rest of mathematics and for physics. Second, more by instinct than design, the role of each of the five Acts does indeed follow (more or less) the classical structure of a Shakespearean drama; in particular, the anticipated “Climax” is indeed Act III: “Curvature.” It was in fact years after I had begun work on the book that one day it suddenly became clear to me that what I had been composing all along had been a mathematical drama in five acts. That very day I “corrected” the title of the work, and correspondingly changed its five former “Parts” into “Acts”:

- Act I: The Nature of Space
- Act II: The Metric
- Act III: Curvature
- Act IV: Parallel Transport
- Act V: Forms

The first four Acts fulfill the promise of a self-contained, geometrical introduction to Differential Geometry. Act IV is the true mathematical powerhouse that finally makes it possible to provide geometric proofs of many of the assertions made in the first three Acts.

Several aspects of the subject matter are as unorthodox (in a first course) as the geometrical methods by which they are treated. Here we shall describe only the three most important examples.

First, the climax within the climax of Act III is the Global Gauss–Bonnet Theorem—a remarkable link between local geometry and global topology. While the inclusion of this topic is standard, our treatment of it is not. Indeed, we celebrate its centrality and fundamental importance with an extravagant display of mathematical fireworks: we devote five chapters to it, offering up four quite distinct proofs, each one shedding new light on the result, and on the nature of Differential Geometry itself.

Second, the transition (usually in graduate school) from 2-dimensional surfaces to n-dimensional spaces (called “manifolds”) is often confusing and intimidating for students. Chapter 29—the second longest chapter of the book—seeks to bridge this gap by focusing (initially) on the curvature of 3-dimensional manifolds, which can be visualized; yet we frame the discussion so as to apply to any number of dimensions. We use this approach to provide an intuitive, geometrical, yet technically complete, introduction to the famous Riemann tensor, which measures the curvature of an n-dimensional manifold.

Third, having committed to a full treatment of the Riemann tensor, we felt it would have been immoral to have hidden from the reader its single greatest triumph in the arena of the natural world. We therefore conclude Act IV with a prolonged, geometrical introduction to Einstein’s glorious General Theory of Relativity, which explains gravity as the curvature impressed upon 4-dimensional spacetime by matter and energy. This is the third longest chapter of the book. Not only does it treat (in complete geometrical detail) the famous Gravitational Field Equation (which Einstein discovered in 1915) but it also explains some of the most recent and exciting discoveries regarding its implications for black holes, gravitational waves, and cosmology!

Now let us turn to Act V, which is quite different in character from the four Acts that precede it, for it seeks to accomplish a second objective of the work, one that is quite distinct from the first, but no less ambitious.

Even the most rabid geometrical zealot must concede that Atiyah’s diabolical machine (described in the opening quotation) is a necessary evil; but if we must calculate, let us at least

[^16]: As I did in VCA, I strongly recommend Stillwell’s (2010) masterpiece, *Mathematics and Its History*, as a companion to this book, for it provides deeply insightful and detailed analysis of many historical developments that we can only touch on here.

<!-- page 23 -->

do so gracefully! Fortunately, starting in 1900, Élie Cartan developed a powerful and elegant new method of computation, initially to investigate Lie Groups, but later to provide a new approach to Differential Geometry.

Cartan’s discovery is called the “Exterior Calculus,” and the objects it studies and differentiates and integrates are called “Differential Forms,” here abbreviated simply to Forms. We shall ultimately follow Cartan’s lead, illustrating his method’s power and elegance in the final chapter of Act V—the longest chapter of the book—reproving symbolically results that were proven geometrically in the first four Acts. But Forms will carry us beyond what was possible in the first four Acts: in particular, they will provide a beautifully efficient method of calculating the Riemann tensor of an n-manifold, via its curvature 2-forms.

First, however, we shall fully develop Cartan’s ideas in their own right, providing a self-contained introduction to Forms that is completely independent of the first four Acts. Lest there be any confusion, we repeat, the first six chapters—out of seven—of Act V make no reference whatsoever to Differential Geometry! We have done this because Forms find fruitful applications across diverse areas of mathematics, physics, and other disciplines. Our aim is to make Forms accessible to the widest possible range of readers, even if their primary interest is not Differential Geometry.

To that end, we have sought to treat Forms much more intuitively and geometrically than is customary. That said, the reader should be under no illusions: the principal purpose of Act V is to construct, at the undergraduate level, the “Devil’s machine”—a remarkably powerful method of computation.

The immense power of these Forms is reminiscent of the complex numbers: a tiny drop goes in, and an ocean pours out—Cartan’s Forms explain vastly more than was asked of them by their discoverer, a sure sign that he had hit upon Platonic Forms!

To give just one example, Forms unify and clarify all of Vector Calculus, in a way that would be a revelation to undergraduates, if only they were permitted to see it. Indeed, Green’s Theorem, Gauss’s Theorem, and Stokes’s Theorem are merely different manifestations of a single theorem about Forms that is simpler than any of these special cases! Despite the indisputable importance of Differential Forms across mathematics and physics, most undergraduates will leave college without ever having seen them, and I have long considered this a scandal. Only a precious handful[^17] of undergraduate textbooks (on either Vector Calculus or Differential Geometry) even mention their existence, and they are instead relegated to graduate school.

This lamentable state of affairs is now well into its second century, and I see no signs of an impending sea change. In response, Act V seeks not to curse the dark, but rather to light a candle,[^18] striving to convince the reader that Cartan’s Forms (and their underlying “tensors”) are as simple as they are beautiful, and that they (and the name Cartan!) deserve to become a standard part of the undergraduate curriculum. This is the brazenly ambitious goal of Act V. After drowning the reader in pure Geometry for the first four Acts, we hope that the computational aspect of this final Act may serve as a suitably cathartic dénouement!

Before we close, let us simply list some housekeeping details:

[^17]: See Further Reading, at the end of this book.

[^18]: Ours is certainly not the first such candle to be lit. Indeed, just as our work was nearing completion, Fortney (2018) published an entire book devoted to this same goal. However, Fortney’s work does not include any discussion of Differential Geometry, and, at 461 pages, Fortney’s book is considerably longer than the 100-page introduction to Forms contained in Act V of this book.

<!-- page 24 -->

- First, I have made no attempt to write this book as a classroom textbook. While I hope that some brave souls may nevertheless choose to use it for that purpose—as some previously did with VCA—my primary goal has been to communicate a majestic and powerful subject to the reader as honestly and as lucidly as I am able, regardless of whether that reader is a tender neophyte, or a hardened expert.
- My selection of topics may seem eclectic at times: for example, why is no attention paid to the fascinating and important topic of minimal surfaces? Frequently, as in this case, it is for one (or both) of the following two reasons: (1) our focus is on intrinsic geometry, not extrinsic[^19] geometry; (2) an excellent literature already exists on the subject; in such cases, I have tried to provide useful pointers in the Further Reading section at the end of the book.
- Equations are numbered with (ROUND) brackets, while figures are numbered with [SQUARE] brackets.
- Bold italics are used to highlight the definition of a new term.
- For ease of reference when flipping through the book, noteworthy results are framed, while doubly remarkable facts are double-framed. In the entire work, only a handful of results are so fundamental that they are triple-framed; we hope the reader will enjoy finding them, like Easter eggs.
- I have tried to make you, the reader, into an active participant in developing the ideas. For example, as an argument progresses, I have frequently and deliberately placed a pair of logical stepping stones sufficiently far apart that you may need to pause and stretch slightly to pass from one to the next. Such places are marked “[exercise]”; they often require nothing more than a simple calculation or a moment of reflection.
- Last, we encourage the reader to take full advantage of the Index; its creation was a painful labour of love!

We bring this Prologue to a close with a broader philosophical objective of the work, one that transcends the specific mathematics we shall seek to explain.

One of the rights [sic] of passage from mathematical adolescence to adulthood is the ability to distinguish true miracles from false miracles. Mathematics itself is replete with the former, but examples of the latter also abound: “I can’t believe all those ugly terms cancelled and left me such a beautifully simple answer!”; or, “I can’t believe that this complicated expression has such a simple meaning!”

Rather than congratulating oneself in such a circumstance, one should instead hang one’s head in shame. For if all those ugly terms cancelled, they should never have been there in the first place! And if that complicated expression has a wonderfully simple meaning, it should never have been that complicated in the first place!

In my own case, I am embarrassed to confess that mathematical puberty lasted well into my 20s, and I only started to grow up once I became a graduate student, thanks to the marvellous twin influences of Penrose and of my close friend George Burnett-Stuart, a fellow advisee of Penrose.

The Platonic Forms of mathematical reality are always perfectly beautiful and they are always perfectly simple; transient impressions to the contrary are manifestations of our own imperfection. My hope is that this book may help nudge the reader towards humility in the face of this perfection, just as my two friends first nudged me down this path, so many years ago amidst the surreal, Escher-like spires of Oxford.

<p align="right">T. N.</p>

Mill Valley, California
Newtonmas, 2019

[^19]: The meanings of “intrinsic” and “extrinsic” are explained in Section 1.4.
