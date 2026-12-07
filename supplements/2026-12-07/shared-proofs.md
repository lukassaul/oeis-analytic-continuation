# Shared structural evidence — December 7, 2026

## Roman residue Fourier

The precise convention used here is the pinned A006968 2024 Python program and A002963 PARI program: repeat M for thousands, with ordinary subtractive hundreds, tens, units. This explicit rule resolves the previously uninspected large-number convention. Other conventions are not asserted equivalent.

For n=1000q+r, 0<=r<1000, the cost is cq+g(r). For letter length c=1 and g sums the digit table (0,1,2,3,2,1,2,3,4,2). For stroke cost c=4 and the three digit tables, from units upwards, are (0,1,2,3,3,2,3,4,5,3), (0,2,4,6,4,2,4,6,8,4), (0,2,4,6,5,3,5,7,9,6). These follow directly by adding the costs of each emitted symbol. The tables include residue0, so multiples of1000 need no patch; actual offset is1.

Set h_r=g(r)-cr/1000 and H_k=1000^(-1) sum_r h_r exp(-2*pi*i*k*r/1000). Finite Fourier orthogonality proves sum_k H_k exp(2*pi*i*k*n/1000)=h_(n mod1000). Hence F(z)=cz/1000+sum_k H_k exp(2*pi*i*k*z/1000) recovers every actual integer. It is entire and has no branch choices. F(i)=ci/1000+sum_k H_k exp(-2*pi*k/1000), an exact finite expression. Selection within an intrinsic growth class remains unassessed; no arbitrary entire interpolation is used.

## Formal plane-multigraph parents

Complete pinned supporting exports and implementations retain orientation/initial-index distinctions. Let H(x)=sum_(j>=0) A007165(j+1)x^j; its fixed germ H(0)=1 satisfies H=1+xH(3-2H)+x^2 H^2(H+2), equivalently H=(1+xH)(1+2xH)/(1+2xH-x^2H^2). Let C(t)=t+D(t)^3/(1-D(t)^2), D(t)=t+t^2 H(t^2)C(t). The valuation gives unique formal solutions and recovers the vertical-symmetry parent.

Let beta(t)=sum_j A003168(j)t^(2j+1), with (beta-2beta^3)/(1-beta^2)=t, beta=t+O(t^3). Let P(x)=sum_(n>=1) A003169(n)x^n, P=x(1+P)/(1-P)^2, P(0)=0. These are structural algebraic germs. The A007166/167/168 Euler system, cyclic group substitutions and integer-index mappings are spelled out in their records. Read's graph-to-formula equivalence is deferred. An algebraic or Euler generating function is not itself a continuation in its coefficient index.

## Bounded definition audits

Holton, Stable trees, introduction and Lemma1 establish the deletion-stabilizer definition and leaf-bunch criterion; single vertex and edge are retained as exceptional stable cases. No new enumeration theorem is asserted.

Diaconis–Graham–Sturmfels, Primitive Partition Identities, introduction/section2/Table3: homogeneous primitivity excludes equal-length proper subidentities. A007343 and A007344 are cumulative in the allowed part bound, not exact-maximum counts. Degree6 means three parts on each side. Fixed-degree chamber decomposition is only a next test.

Kreweras, Les preordres totaux compatibles avec un ordre partiel, section4.1–4.2/page20 supplies surjective strict alternating-word counts; A006329 uses m=n+1 and r=n-1. Zeilberger, Proof of the ASM Conjecture, pages4–5 defines the two-row Magog arrays; A006947 requires a shifted size relative to its pinned implementation. Full coefficient-index literature and selection audits remain unassessed throughout.
