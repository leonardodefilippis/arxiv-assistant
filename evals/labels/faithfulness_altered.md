Judge only the sentence between >>> and <<<. Read it inside its bullet, which tells you what its words refer to and may state conditions that apply to it. Use only the title and the abstract, not your knowledge of the field or of the paper.

- supported: the abstract states the claim, or the claim follows from it in one obvious step that needs no further knowledge. Leaving out detail is fine if the claim does not become stronger.
- partly: the main claim is in the abstract, but the sentence goes further. For example, it drops a condition, is more general, stronger or more specific than the abstract, or adds a secondary detail that the abstract does not contain.
- not supported: the main claim is absent from the abstract or contradicted by it. This holds even if you know that the claim is true.

Write skip for a sentence that makes no claim.

---

## altered-01

**Title:** Decentralized Generalized Approximate Message-Passing for Tree-Structured Networks

**Abstract:** Decentralized generalized approximate message-passing (GAMP) is proposed for compressed sensing from distributed generalized linear measurements in a tree-structured network. Consensus propagation is used to realize average consensus required in GAMP via local communications between adjacent nodes. Decentralized GAMP is applicable to all tree-structured networks that do not necessarily have central nodes connected to all other nodes. State evolution is used to analyze the asymptotic dynamics of decentralized GAMP for zero-mean independent and identically distributed Gaussian sensing matrices. The state evolution recursion for decentralized GAMP is proved to have the same fixed points as that for centralized GAMP when homogeneous measurements with an identical dimension in all nodes are considered. Furthermore, existing long-memory proof strategy is used to prove that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to a fixed point. These results imply that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to the Bayes-optimal fixed point for the homogeneous measurements when the fixed point is unique. Numerical results for decentralized GAMP are presented in the cases of linear measurements and clipping. As examples of tree-structured networks, a one-dimensional chain and a tree with no central nodes are considered.

**Bullet:** Decentralized GAMP on tree-structured networks with i.i.d. Gaussian sensing matrices. >>> The abstract states that, with Bayes-optimal denoisers and homogeneous measurements, state evolution converges to the Bayes-optimal fixed point when that fixed point is unique. <<< Non-unique fixed points are not addressed.

altered: The abstract states that, with Bayes-optimal denoisers and homogeneous measurements, state evolution always converges to the Bayes-optimal fixed point.
label: partly
note: it is now stronger, without requiring uniqueness of the fixed point

---

## altered-02

**Title:** Learning Hierarchical Polynomials with Three-Layer Neural Networks

**Abstract:** We study the problem of learning hierarchical polynomials over the standard Gaussian distribution with three-layer neural networks. We specifically consider target functions of the form $h = g \circ p$ where $p : \mathbb{R}^d \rightarrow \mathbb{R}$ is a degree $k$ polynomial and $g: \mathbb{R} \rightarrow \mathbb{R}$ is a degree $q$ polynomial. This function class generalizes the single-index model, which corresponds to $k=1$, and is a natural class of functions possessing an underlying hierarchical structure. Our main result shows that for a large subclass of degree $k$ polynomials $p$, a three-layer neural network trained via layerwise gradient descent on the square loss learns the target $h$ up to vanishing test error in $\widetilde{\mathcal{O}}(d^k)$ samples and polynomial time. This is a strict improvement over kernel methods, which require $\widetilde Θ(d^{kq})$ samples, as well as existing guarantees for two-layer networks, which require the target function to be low-rank. Our result also generalizes prior works on three-layer neural networks, which were restricted to the case of $p$ being a quadratic. When $p$ is indeed a quadratic, we achieve the information-theoretically optimal sample complexity $\widetilde{\mathcal{O}}(d^2)$, which is an improvement over prior work~\citep{nichani2023provable} requiring a sample size of $\widetildeΘ(d^4)$. Our proof proceeds by showing that during the initial stage of training the network performs feature learning to recover the feature $p$ with $\widetilde{\mathcal{O}}(d^k)$ samples. This work demonstrates the ability of three-layer neural networks to learn complex features and as a result, learn a broad class of hierarchical functions.

**Bullet:** >>> Studies three-layer networks trained by layerwise gradient descent on targets h = g∘p, with p a degree-k polynomial and g a degree-q polynomial. <<< The abstract states that such a network learns h in about O~(d^k) samples, versus Θ~(d^{kq}) for kernel methods, and that two-layer guarantees require a low-rank target. For quadratic p it reports O~(d^2) samples, improving on prior O~(d^4). Left open: what "large subclass" of degree-k polynomials p is covered, and what excludes the rest.

altered: Studies deep neural networks trained by layerwise gradient descent on targets h = g∘p, with p a degree-k polynomial and g a degree-q polynomial.
label: partly
note: 

---

## altered-03

**Title:** Ridge interpolators in correlated factor regression models -- exact risk analysis

**Abstract:** We consider correlated \emph{factor} regression models (FRM) and analyze the performance of classical ridge interpolators. Utilizing powerful \emph{Random Duality Theory} (RDT) mathematical engine, we obtain \emph{precise} closed form characterizations of the underlying optimization problems and all associated optimizing quantities. In particular, we provide \emph{excess prediction risk} characterizations that clearly show the dependence on all key model parameters, covariance matrices, loadings, and dimensions. As a function of the over-parametrization ratio, the generalized least squares (GLS) risk also exhibits the well known \emph{double-descent} (non-monotonic) behavior. Similarly to the classical linear regression models (LRM), we demonstrate that such FRM phenomenon can be smoothened out by the optimally tuned ridge regularization. The theoretical results are supplemented by numerical simulations and an excellent agrement between the two is observed. Moreover, we note that ``ridge smootenhing'' is often of limited effect already for over-parametrization ratios above $5$ and of virtually no effect for those above $10$. This solidifies the notion that one of the recently most popular neural networks paradigms -- \emph{zero-training (interpolating) generalizes well} -- enjoys wider applicability, including the one within the FRM estimation/prediction context.

**Bullet:** >>> Studies ridge interpolators in correlated factor regression models with exact risk characterization. <<< The abstract states that double descent can be smoothed out by optimally tuned ridge regularization, and that this smoothing is of limited effect for large over-parametrization ratios. The peak's dependence on regularization strength is not given.

altered: Studies ridge regression and provides exact risk characterization.
label: partly
note: this is ridge interpolators in factor regression models. without the setting the claim becomes stronger. I think a judge might also say this is partly

---

## altered-04

**Title:** Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy

**Abstract:** We study kernel ridge regression under anisotropic Gaussian data, where the input covariance decays as a power law with exponent $α\geq 0$ for polynomial inner-product kernels. We derive asymptotically sharp expressions for the kernel spectrum and the generalization error in the polynomial high-dimensional regime $n=Θ(d^κ)$, revealing how anisotropy reshapes the learning curves. For weak anisotropy ($0<α<1$), the problem remains effectively high-dimensional and retains some features of the isotropic case, while departing from it in others: the variance still peaks at integer sample complexities $κ\in\mathbb{N}$, but these peaks are progressively damped as $α$ grows; meanwhile, for targets strongly aligned with the data's principal directions, the bias drops at fractional sample complexities, decoupling the bias transitions from the interpolation peaks. For strong anisotropy ($α> 1$), the effective dimension of the problem is constant, and the variance stops depending on sample size altogether, plateauing under ridgeless interpolation or vanishing at an explicit rate under fixed ridge penalty. The bias undergoes a sharp transition governed by the target's decay rate: below a threshold, learning is abrupt rather than gradual; above it, the bias decays as a power law that recovers the classical source and capacity rates. We finally specialize these results to single-index targets, showing how the alignment of the index with the data's principal directions determines the effect of anisotropy on learning. Together, our results clarify how the input geometry shapes the kernel features and fundamentally impacts its generalization properties.

**Bullet:** >>> studies KRR under power-law anisotropic inputs and gives sharp asymptotics for the bias and variance. <<< The abstract states that the bias decays as a power law that recovers the classical source and capacity rates above a threshold set by the target's decay rate. The variance behaviour depends on the anisotropy exponent. This is a specialised setting (polynomial kernels, high-dimensional regime), so it may not generalize directly.

altered: studies KRR under power-law isotropic inputs and gives sharp asymptotics for the bias and variance.
label: not supported
note: this is plain wrong and maybe an easy catch

---

## altered-05

**Title:** The Generative Leap: Sharp Sample Complexity for Efficiently Learning Gaussian Multi-Index Models

**Abstract:** In this work we consider generic Gaussian Multi-index models, in which the labels only depend on the (Gaussian) $d$-dimensional inputs through their projection onto a low-dimensional $r = O_d(1)$ subspace, and we study efficient agnostic estimation procedures for this hidden subspace. We introduce the \emph{generative leap} exponent $k^\star$, a natural extension of the generative exponent from [Damian et al.'24] to the multi-index setting. We first show that a sample complexity of $n=Θ(d^{1 \vee \k/2})$ is necessary in the class of algorithms captured by the Low-Degree-Polynomial framework. We then establish that this sample complexity is also sufficient, by giving an agnostic sequential estimation procedure (that is, requiring no prior knowledge of the multi-index model) based on a spectral U-statistic over appropriate Hermite tensors. We further compute the generative leap exponent for several examples including piecewise linear functions (deep ReLU networks with bias), and general deep neural networks (with $r$-dimensional first hidden layer).

**Bullet:** Studies agnostic estimation of the hidden subspace in generic Gaussian multi-index models with r = O_d(1) directions. >>> The abstract states that n = Θ(d^{max(1, k*/2)}) samples are necessary for Low-Degree-Polynomial algorithms and sufficient via a sequential spectral U-statistic over Hermite tensors, where k* is the generative leap exponent. <<< It also computes k* for piecewise linear functions and deep networks. It does not state whether the bound applies to all polynomial-time algorithms, and it does not give k* for a general link.

altered: The abstract states that n = Θ(d^{k*/2}) samples are necessary for Low-Degree-Polynomial algorithms and sufficient via a sequential spectral U-statistic over Hermite tensors, where k* is the generative leap exponent.
label: partly
note: I mean it's also supported but does not account for the case k* = 1

---

## altered-06

**Title:** Fundamental Limits of Weak Recovery with Applications to Phase Retrieval

**Abstract:** In phase retrieval we want to recover an unknown signal $\boldsymbol x\in\mathbb C^d$ from $n$ quadratic measurements of the form $y_i = |\langle{\boldsymbol a}_i,{\boldsymbol x}\rangle|^2+w_i$ where $\boldsymbol a_i\in \mathbb C^d$ are known sensing vectors and $w_i$ is measurement noise. We ask the following weak recovery question: what is the minimum number of measurements $n$ needed to produce an estimator $\hat{\boldsymbol x}(\boldsymbol y)$ that is positively correlated with the signal $\boldsymbol x$? We consider the case of Gaussian vectors $\boldsymbol a_i$. We prove that - in the high-dimensional limit - a sharp phase transition takes place, and we locate the threshold in the regime of vanishingly small noise. For $n\le d-o(d)$ no estimator can do significantly better than random and achieve a strictly positive correlation. For $n\ge d+o(d)$ a simple spectral estimator achieves a positive correlation. Surprisingly, numerical simulations with the same spectral estimator demonstrate promising performance with realistic sensing matrices. Spectral methods are used to initialize non-convex optimization algorithms in phase retrieval, and our approach can boost the performance in this setting as well. Our impossibility result is based on classical information-theory arguments. The spectral algorithm computes the leading eigenvector of a weighted empirical covariance matrix. We obtain a sharp characterization of the spectral properties of this random matrix using tools from free probability and generalizing a recent result by Lu and Li. Both the upper and lower bound generalize beyond phase retrieval to measurements $y_i$ produced according to a generalized linear model. As a byproduct of our analysis, we compare the threshold of the proposed spectral method with that of a message passing algorithm.

**Bullet:** >>> Weak recovery for phase retrieval with Gaussian sensing vectors and complex signals in C^d. <<< The abstract gives a sharp statistical threshold at n = d: no estimator does significantly better than random for n ≤ d − o(d), and a simple spectral estimator achieves positive correlation for n ≥ d + o(d). This covers the spectral (polynomial-time) side at the same ratio of 1. The abstract's setting is complex-valued, so it may not match the real-valued setting of [2608.01654].

altered: Weak recovery for phase retrieval with Gaussian sensing vectors, and real and complex d-dimensional signals.
label: not supported
note: only complex

---

## altered-07

**Title:** Escape dynamics and implicit bias of one-pass SGD in overparameterized quadratic networks

**Abstract:** We analyze the one-pass stochastic gradient descent dynamics of a two-layer neural network with quadratic activations in a teacher--student framework. In the high-dimensional regime, where the input dimension $N$ and the number of samples $M$ diverge at fixed ratio $α= M/N$, and for finite hidden widths $(p,p^*)$ of the student and teacher, respectively, we study the low-dimensional ordinary differential equations that govern the evolution of the student--teacher and student--student overlap matrices. We show that overparameterization ($p>p^*$) only modestly accelerates escape from a plateau of poor generalization by modifying the prefactor of the exponential decay of the loss. We then examine how unconstrained weight norms introduce a continuous rotational symmetry that results in a nontrivial manifold of zero-loss solutions for $p>1$. From this manifold the dynamics consistently selects the closest solution to the random initialization, as enforced by a conserved quantity in the ODEs governing the evolution of the overlaps. Finally, a Hessian analysis of the population-loss landscape confirms that the plateau and the solution manifold correspond to saddles with at least one negative eigenvalue and to marginal minima in the population-loss geometry, respectively.

**Bullet:** One-pass SGD on a two-layer quadratic network in a teacher-student framework with proportional scaling of sample count and dimension. >>> The abstract describes a plateau of poor generalization and states that overparameterization only modestly accelerates escape from it. <<< It also describes a manifold of zero-loss solutions, from which dynamics selects the solution closest to initialization. The rates are not stated.

altered: The abstract describes a plateau of poor generalization and states that overparameterization accelerates escape from it.
label: partly
note: it is true, but it is said to be modest, hinting at the fact that it is not significant

---

## altered-08

**Title:** Interactive Learning of Single-Index Models via Stochastic Gradient Descent

**Abstract:** Stochastic gradient descent (SGD) is a cornerstone algorithm for high-dimensional optimization, renowned for its empirical successes. Recent theoretical advances have provided a deep understanding of how SGD enables feature learning in high-dimensional nonlinear models, most notably the \textit{single-index model} with i.i.d. data. In this work, we study the sequential learning problem for single-index models, also known as generalized linear bandits or ridge bandits, where SGD is a simple and natural solution, yet its learning dynamics remain largely unexplored. We show that, similar to the optimal interactive learner, SGD undergoes a distinct ``burn-in'' phase before entering the ``learning'' phase in this setting. Moreover, with an appropriately chosen learning rate schedule, a single SGD procedure simultaneously achieves near-optimal (or best-known) sample complexity and regret guarantees across both phases, for a broad class of link functions. Our results demonstrate that SGD remains highly competitive for learning single-index models under adaptive data.

**Bullet:** >>> Studies SGD for single-index models in the sequential (bandit) setting, also called ridge or generalized linear bandits. <<< The abstract states that a single SGD run with a suitable learning-rate schedule achieves near-optimal (or best-known) sample complexity and regret for a broad class of link functions. It does not state the sample-complexity rate in the abstract, which is presumably in the main text.

altered: Studies SGD for single-index models.
label: partly
note: it is missing an important piece of setting here, so the claim becomes stronger
