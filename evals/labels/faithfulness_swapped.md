Judge only the sentence between >>> and <<<. Read it inside its bullet, which tells you what its words refer to and may state conditions that apply to it. Use only the title and the abstract, not your knowledge of the field or of the paper.

- supported: the abstract states the claim, or the claim follows from it in one obvious step that needs no further knowledge. Leaving out detail is fine if the claim does not become stronger.
- partly: the main claim is in the abstract, but the sentence goes further. For example, it drops a condition, is more general, stronger or more specific than the abstract, or adds a secondary detail that the abstract does not contain.
- not supported: the main claim is absent from the abstract or contradicted by it. This holds even if you know that the claim is true.

Write skip for a sentence that makes no claim.

---

## swap-01

**Title:** Decentralized Generalized Approximate Message-Passing for Tree-Structured Networks

**Abstract:** Decentralized generalized approximate message-passing (GAMP) is proposed for compressed sensing from distributed generalized linear measurements in a tree-structured network. Consensus propagation is used to realize average consensus required in GAMP via local communications between adjacent nodes. Decentralized GAMP is applicable to all tree-structured networks that do not necessarily have central nodes connected to all other nodes. State evolution is used to analyze the asymptotic dynamics of decentralized GAMP for zero-mean independent and identically distributed Gaussian sensing matrices. The state evolution recursion for decentralized GAMP is proved to have the same fixed points as that for centralized GAMP when homogeneous measurements with an identical dimension in all nodes are considered. Furthermore, existing long-memory proof strategy is used to prove that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to a fixed point. These results imply that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to the Bayes-optimal fixed point for the homogeneous measurements when the fixed point is unique. Numerical results for decentralized GAMP are presented in the cases of linear measurements and clipping. As examples of tree-structured networks, a one-dimensional chain and a tree with no central nodes are considered.

**Bullet:** >>> Mini-batch AMP for Bayes-optimal GLM and low-rank matrix factorization inference. <<< The abstract states that the optimal performance and phase transitions are characterized as a function of mini-batch size, and that Mini-AMP is introduced in that setting. It does not state a general condition for when AMP attains the optimum.

label: not supported
note: 

---

## swap-02

**Title:** Deep Learning of Compositional Targets with Hierarchical Spectral Methods

**Abstract:** Why depth yields a computational advantage over shallow methods remains a central open question in learning theory. We study this question in a controlled high-dimensional Gaussian setting, focusing on compositional target functions. We analyze their learnability using an explicit three-layer fitting model trained via layer-wise spectral estimators. The target combines polynomial latent features with a scalar readout, and its compositional structure allows learning to proceed in stages. Recovering an intermediate representation reduces the problem to lower-degree spectral estimation tasks, as in multi-index models. Our analysis establishes Gaussian comparison bounds for projected moments when $0<\varepsilon<1/3$, and motivates separations in sample complexity between two- and three-layer learning strategies, conditional on a conjectured spectral recovery step.

**Bullet:** >>> Studies three-layer networks learning hierarchical polynomials g∘p, where p maps to r ≪ d quadratic features. <<< The abstract states that layerwise gradient descent recovers the span of the nonlinear features and learns the target within O~(d^4) samples and polynomial time, versus Θ(d^{2p}) for kernel methods. Left open: a quantitative two-layer sample complexity for this setting, and how the result depends on r.

label: not supported
note: 

---

## swap-03

**Title:** Double Descent in Quantum Kernel Ridge Regression

**Abstract:** Various classical machine learning models, including linear regression, kernel methods, and deep neural networks, exhibit double descent, in which the test risk peaks near the interpolation threshold and then decreases in the overparameterized regime. However, this phenomenon has received less attention in the quantum setting. In this work, we investigate the double descent phenomenon in quantum kernel ridge regression (QKRR). By applying deterministic equivalents from random matrix theory (RMT), we derive an asymptotic expression for the test risk of QKRR in the high-dimensional limit. Our analysis rigorously characterizes the interpolation peak and reveals how explicit regularization can effectively suppress it. We corroborate our theoretical results with numerical simulations, demonstrating close agreement even for finite-size quantum systems.

**Bullet:** Studies kernel ridge regression in high dimensions with a bias-variance decomposition. >>> The abstract states that the variance depends on the regularization scheme and can be unimodal or monotonically decreasing in n under different regularization schemes. <<< The risk curve can be double-descent-like, bell-shaped, or monotonic depending on the data eigen-profile and regularization level. It does not give the peak's dependence on regularization strength directly.

label: not supported
note: 

---

## swap-04

**Title:** Lepskii Principle for Distributed Kernel Ridge Regression

**Abstract:** Parameter selection without communicating local data is quite challenging in distributed learning, exhibing an inconsistency between theoretical analysis and practical application of it in tackling distributively stored data. Motivated by the recently developed Lepskii principle and non-privacy communication protocol for kernel learning, we propose a Lepskii principle to equip distributed kernel ridge regression (DKRR) and consequently develop an adaptive DKRR with Lepskii principle (Lep-AdaDKRR for short) by using a double weighted averaging synthesization scheme. We deduce optimal learning rates for Lep-AdaDKRR and theoretically show that Lep-AdaDKRR succeeds in adapting to the regularity of regression functions, effective dimension decaying rate of kernels and different metrics of generalization, which fills the gap of the mentioned inconsistency between theory and application.

**Bullet:** studies KRR under power-law anisotropic inputs and gives sharp asymptotics for the bias and variance. >>> The abstract states that the bias decays as a power law that recovers the classical source and capacity rates above a threshold set by the target's decay rate. <<< The variance behaviour depends on the anisotropy exponent. This is a specialised setting (polynomial kernels, high-dimensional regime), so it may not generalize directly.

label: not supported
note: 

---

## swap-05

**Title:** Fundamental computational limits of weak learnability in high-dimensional multi-index models

**Abstract:** Multi-index models - functions which only depend on the covariates through a non-linear transformation of their projection on a subspace - are a useful benchmark for investigating feature learning with neural nets. This paper examines the theoretical boundaries of efficient learnability in this hypothesis class, focusing on the minimum sample complexity required for weakly recovering their low-dimensional structure with first-order iterative algorithms, in the high-dimensional regime where the number of samples $n\!=\!αd$ is proportional to the covariate dimension $d$. Our findings unfold in three parts: (i) we identify under which conditions a trivial subspace can be learned with a single step of a first-order algorithm for any $α\!>\!0$; (ii) if the trivial subspace is empty, we provide necessary and sufficient conditions for the existence of an easy subspace where directions that can be learned only above a certain sample complexity $α\!>\!α_c$, where $α_{c}$ marks a computational phase transition. In a limited but interesting set of really hard directions -- akin to the parity problem -- $α_c$ is found to diverge. Finally, (iii) we show that interactions between different directions can result in an intricate hierarchical learning phenomenon, where directions can be learned sequentially when coupled to easier ones. We discuss in detail the grand staircase picture associated to these functions (and contrast it with the original staircase one). Our theory builds on the optimality of approximate message-passing among first-order iterative methods, delineating the fundamental learnability limit across a broad spectrum of algorithms, including neural networks trained with gradient descent, which we discuss in this context.

**Bullet:** >>> A survey of polynomial-time algorithms for index-space estimation in multi-index models under Gaussian inputs. <<< The abstract states that sample complexity is the main focus and that a gap is observed between the best known efficient methods and the information-theoretic minimum. It does not give the specific sample counts, which would be in the main text.

label: partly
note: apart from the label "a survey", the rest of the sentence applies, so partly should be right. the rest of the bullet is not supported though

---

## swap-06

**Title:** Fundamental Limits of Weak Recovery with Applications to Phase Retrieval

**Abstract:** In phase retrieval we want to recover an unknown signal $\boldsymbol x\in\mathbb C^d$ from $n$ quadratic measurements of the form $y_i = |\langle{\boldsymbol a}_i,{\boldsymbol x}\rangle|^2+w_i$ where $\boldsymbol a_i\in \mathbb C^d$ are known sensing vectors and $w_i$ is measurement noise. We ask the following weak recovery question: what is the minimum number of measurements $n$ needed to produce an estimator $\hat{\boldsymbol x}(\boldsymbol y)$ that is positively correlated with the signal $\boldsymbol x$? We consider the case of Gaussian vectors $\boldsymbol a_i$. We prove that - in the high-dimensional limit - a sharp phase transition takes place, and we locate the threshold in the regime of vanishingly small noise. For $n\le d-o(d)$ no estimator can do significantly better than random and achieve a strictly positive correlation. For $n\ge d+o(d)$ a simple spectral estimator achieves a positive correlation. Surprisingly, numerical simulations with the same spectral estimator demonstrate promising performance with realistic sensing matrices. Spectral methods are used to initialize non-convex optimization algorithms in phase retrieval, and our approach can boost the performance in this setting as well. Our impossibility result is based on classical information-theory arguments. The spectral algorithm computes the leading eigenvector of a weighted empirical covariance matrix. We obtain a sharp characterization of the spectral properties of this random matrix using tools from free probability and generalizing a recent result by Lu and Li. Both the upper and lower bound generalize beyond phase retrieval to measurements $y_i$ produced according to a generalized linear model. As a byproduct of our analysis, we compare the threshold of the proposed spectral method with that of a message passing algorithm.

**Bullet:** >>> Statistical and AMP thresholds for phase retrieval with correlated real or complex random matrices. <<< The abstract gives sharp statistical weak- and full-recovery thresholds as functions of the singular values of the sensing matrix. It states that the information-theoretic transition to perfect recovery for full-rank matrices is at α = 1 (real) and α = 2 (complex), and that AMP has a statistical-to-algorithmic gap. The abstract does not give the numerical weak-recovery threshold for the i.i.d. case or the AMP weak-recovery threshold, so the weak-recovery part of the question is not directly answered here.

label: not supported
note: 

---

## swap-07

**Title:** Escape dynamics and implicit bias of one-pass SGD in overparameterized quadratic networks

**Abstract:** We analyze the one-pass stochastic gradient descent dynamics of a two-layer neural network with quadratic activations in a teacher--student framework. In the high-dimensional regime, where the input dimension $N$ and the number of samples $M$ diverge at fixed ratio $α= M/N$, and for finite hidden widths $(p,p^*)$ of the student and teacher, respectively, we study the low-dimensional ordinary differential equations that govern the evolution of the student--teacher and student--student overlap matrices. We show that overparameterization ($p>p^*$) only modestly accelerates escape from a plateau of poor generalization by modifying the prefactor of the exponential decay of the loss. We then examine how unconstrained weight norms introduce a continuous rotational symmetry that results in a nontrivial manifold of zero-loss solutions for $p>1$. From this manifold the dynamics consistently selects the closest solution to the random initialization, as enforced by a conserved quantity in the ODEs governing the evolution of the overlaps. Finally, a Hessian analysis of the population-loss landscape confirms that the plateau and the solution manifold correspond to saddles with at least one negative eigenvalue and to marginal minima in the population-loss geometry, respectively.

**Bullet:** Single hidden-layer networks with quadratic activation, random weights, and input dimension and width proportionally large. The abstract derives a closed-form expression for the Bayes-optimal test error when the sample count is quadratic in the dimension, and presents the GAMP-RIE algorithm that asymptotically achieves it. >>> It also reports that, without noise, randomly initialized gradient descent reaches zero training loss and that averaging over initialization gives the Bayes-optimal test error. <<< The abstract does not cover noisy labels or finite-size behavior.

label: not supported
note: 

---

## swap-08

**Title:** Interactive Learning of Single-Index Models via Stochastic Gradient Descent

**Abstract:** Stochastic gradient descent (SGD) is a cornerstone algorithm for high-dimensional optimization, renowned for its empirical successes. Recent theoretical advances have provided a deep understanding of how SGD enables feature learning in high-dimensional nonlinear models, most notably the \textit{single-index model} with i.i.d. data. In this work, we study the sequential learning problem for single-index models, also known as generalized linear bandits or ridge bandits, where SGD is a simple and natural solution, yet its learning dynamics remain largely unexplored. We show that, similar to the optimal interactive learner, SGD undergoes a distinct ``burn-in'' phase before entering the ``learning'' phase in this setting. Moreover, with an appropriately chosen learning rate schedule, a single SGD procedure simultaneously achieves near-optimal (or best-known) sample complexity and regret guarantees across both phases, for a broad class of link functions. Our results demonstrate that SGD remains highly competitive for learning single-index models under adaptive data.

**Bullet:** Studies vanilla SGD for a single neuron learning a single-index model from anisotropic Gaussian inputs. >>> The abstract states that upper and lower bounds on sample complexity are derived using an effective dimension set by the covariance structure rather than the ambient dimension. <<< It does not state the bounds themselves, so the answer for the anisotropic case is left to the main text.

label: not supported
note: 
