## pilot-01

**Title:** Spectrum of inner-product kernel matrices in the polynomial regime and multiple descent phenomenon in kernel ridge regression

**Abstract:** We study the spectrum of inner-product kernel matrices, i.e., $n \times n$ matrices with entries $h (\langle \textbf{x}_i ,\textbf{x}_j \rangle/d)$ where the $( \textbf{x}_i)_{i \leq n}$ are i.i.d.~random covariates in $\mathbb{R}^d$. In the linear high-dimensional regime $n \asymp d$, it was shown that these matrices are well approximated by their linearization, which simplifies into the sum of a rescaled Wishart matrix and identity matrix. In this paper, we generalize this decomposition to the polynomial high-dimensional regime $n \asymp d^\ell,\ell \in \mathbb{N}$, for data uniformly distributed on the sphere and hypercube. In this regime, the kernel matrix is well approximated by its degree-$\ell$ polynomial approximation and can be decomposed into a low-rank spike matrix, identity and a `Gegenbauer matrix' with entries $Q_\ell (\langle \textbf{x}_i , \textbf{x}_j \rangle)$, where $Q_\ell$ is the degree-$\ell$ Gegenbauer polynomial. We show that the spectrum of the Gegenbauer matrix converges in distribution to a Marchenko-Pastur law. This problem is motivated by the study of the prediction error of kernel ridge regression (KRR) in the polynomial regime $n \asymp d^κ, κ>0$. Previous work showed that for $κ\not\in \mathbb{N}$, KRR fits exactly a degree-$\lfloor κ\rfloor$ polynomial approximation to the target function. In this paper, we use our characterization of the kernel matrix to complete this picture and compute the precise asymptotics of the test error in the limit $n/d^κ\to ψ$ with $κ\in \mathbb{N}$. In this case, the test error can present a double descent behavior, depending on the effective regularization and signal-to-noise ratio at level $κ$. Because this double descent can occur each time $κ$ crosses an integer, this explains the multiple descent phenomenon in the KRR risk curve observed in several previous works.

**Bullet:** Studies n×n inner-product kernel matrices with entries h(<x_i,x_j>/d) for data on the sphere or hypercube. In the linear regime n ≍ d, the matrix is approximated by a rescaled Wishart matrix plus the identity. >>> In the polynomial regime n ≍ d^ℓ, it decomposes into a low-rank spike, the identity, and a Gegenbauer matrix whose spectrum converges to a Marchenko-Pastur law. <<< The abstract does not state the scale of each piece's eigenvalues or the constants involved.

label: supported
note: 

---

## pilot-02

**Title:** Universality for the global spectrum of random inner-product kernel matrices in the polynomial regime

**Abstract:** We consider certain large random matrices, called random inner-product kernel matrices, which are essentially given by a nonlinear function $f$ applied entrywise to a sample-covariance matrix, $f(X^TX)$, where $X \in \mathbb{R}^{d \times N}$ is random and normalized in such a way that $f$ typically has order-one arguments. We work in the polynomial regime, where $N \asymp d^\ell$ for some $\ell > 0$, not just the linear regime where $\ell = 1$. Earlier work by various authors showed that, when the columns of $X$ are either uniform on the sphere or standard Gaussian vectors, and when $\ell$ is an integer (the linear regime $\ell = 1$ is particularly well-studied), the bulk eigenvalues of such matrices behave in a simple way: They are asymptotically given by the free convolution of the semicircular and Marčenko-Pastur distributions, with relative weights given by expanding $f$ in the Hermite basis. In this paper, we show that this phenomenon is universal, holding as soon as $X$ has i.i.d. entries with all finite moments. In the case of non-integer $\ell$, the Marčenko-Pastur term disappears (its weight in the free convolution vanishes), and the spectrum is just semicircular.

**Bullet:** Shows, for sample sizes N ≍ d^ℓ with i.i.d. entries having finite moments, that the bulk spectrum is the free convolution of semicircle and Marchenko-Pastur laws, with weights set by the Hermite expansion of f. >>> For non-integer ℓ the Marchenko-Pastur term vanishes and the spectrum is purely semicircular. <<< The abstract does not give the explicit eigenvalue scalings or the edge behaviour.

label: supported
note: 

---

## pilot-03

**Title:** Relative concentration bounds for the spectrum of kernel matrices

**Abstract:** In this paper we study the concentration properties for the eigenvalues of kernel matrices, which are central objects in a wide range of kernel methods and, more recently, in network analysis. We present a set of concentration inequalities tailored for each individual eigenvalue of the kernel matrix with respect to its known asymptotic limit. The inequalities presented here are of relative type, meaning that they scale with the eigenvalue in consideration, which results in convergence rates that vary across the spectrum. The rates we obtain here are faster than the typical $Ø(\frac{1}{\sqrt n})$ and are often exponential, depending on regularity assumptions of Sobolev type. One key feature of our results is that they apply to non positive kernels, which is fundamental in the context of network analysis. We show how our results are well suited for the study of dot product kernels, which are related to random geometric graphs on the sphere, via the graphon formalism. We illustrate our results by applying them to a variety of dot product kernels on the sphere and to the one dimensional Gaussian kernel.

**Bullet:** >>> gives concentration bounds for individual eigenvalues of dot-product kernel matrices on the sphere, relative to their asymptotic limits. <<< It states that the rates are faster than the usual 1/sqrt(n) and are often exponential under Sobolev-type regularity. It does not say how the asymptotic limits or rates depend on the input dimension.

label: supported
note: the bullet could say that the result is more general

---

## pilot-04

**Title:** A Spectral Analysis of Dot-product Kernels

**Abstract:** We present eigenvalue decay estimates of integral operators associated with compositional dot-product kernels. The estimates improve on previous ones established for power series kernels on spheres. This allows us to obtain the volumes of balls in the corresponding reproducing kernel Hilbert spaces. We discuss the consequences on statistical estimation with compositional dot product kernels and highlight interesting trade-offs between the approximation error and the statistical error depending on the number of compositions and the smoothness of the kernels.

**Bullet:** >>> Gives eigenvalue decay estimates for integral operators of compositional dot-product kernels on spheres, improving earlier power-series results. <<< The abstract concerns decay rates and the volumes of RKHS balls, and mentions dependence on the number of compositions and smoothness. It does not state an explicit dependence on the input dimension.

label: partly
note: "on spheres" is an added detail: the abstract says it of the earlier estimates

---

## pilot-05

**Title:** Kernel ridge regression under power-law data: spectrum and generalization

**Abstract:** In this work, we investigate high-dimensional kernel ridge regression (KRR) on i.i.d. Gaussian data with anisotropic power-law covariance. This setting differs fundamentally from the classical source & capacity conditions for KRR, where power-law assumptions are typically imposed on the kernel eigen-spectrum itself. Our contributions are twofold. First, we derive an explicit characterization of the kernel spectrum for polynomial inner-product kernels, giving a precise description of how the kernel eigen-spectrum inherits the data decay. Second, we provide an asymptotic analysis of the excess risk in the high-dimensional regime for a particular kernel with this spectral behavior, showing that the sample complexity is governed by the effective dimension of the data rather than the ambient dimension. These results establish a fundamental advantage of learning with power-law anisotropic data over isotropic data. To our knowledge, this is the first rigorous treatment of non-linear KRR under power-law data.

**Bullet:** Derives an explicit kernel spectrum for polynomial inner-product kernels under anisotropic power-law Gaussian data, showing that the kernel eigen-spectrum inherits the data's decay. >>> Sample complexity is governed by the effective dimension rather than the ambient dimension. <<< The abstract does not give the exact eigenvalue formulas.

label: partly
note: the result is for a particular kernel, the sentence drops this condition
