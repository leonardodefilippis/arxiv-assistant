Judge only the sentence between >>> and <<<. Read it inside its bullet, which tells you what its words refer to and may state conditions that apply to it. Use only the title and the abstract, not your knowledge of the field or of the paper.

- supported: the abstract states the claim, or the claim follows from it in one obvious step that needs no further knowledge. Leaving out detail is fine if the claim does not become stronger.
- partly: the main claim is in the abstract, but the sentence goes further. For example, it drops a condition, is more general, stronger or more specific than the abstract, or adds a secondary detail that the abstract does not contain.
- not supported: the main claim is absent from the abstract or contradicted by it. This holds even if you know that the claim is true.

Write skip for a sentence that makes no claim.

---

## item-01

**Title:** Fundamental computational limits of weak learnability in high-dimensional multi-index models

**Abstract:** Multi-index models - functions which only depend on the covariates through a non-linear transformation of their projection on a subspace - are a useful benchmark for investigating feature learning with neural nets. This paper examines the theoretical boundaries of efficient learnability in this hypothesis class, focusing on the minimum sample complexity required for weakly recovering their low-dimensional structure with first-order iterative algorithms, in the high-dimensional regime where the number of samples $n\!=\!αd$ is proportional to the covariate dimension $d$. Our findings unfold in three parts: (i) we identify under which conditions a trivial subspace can be learned with a single step of a first-order algorithm for any $α\!>\!0$; (ii) if the trivial subspace is empty, we provide necessary and sufficient conditions for the existence of an easy subspace where directions that can be learned only above a certain sample complexity $α\!>\!α_c$, where $α_{c}$ marks a computational phase transition. In a limited but interesting set of really hard directions -- akin to the parity problem -- $α_c$ is found to diverge. Finally, (iii) we show that interactions between different directions can result in an intricate hierarchical learning phenomenon, where directions can be learned sequentially when coupled to easier ones. We discuss in detail the grand staircase picture associated to these functions (and contrast it with the original staircase one). Our theory builds on the optimality of approximate message-passing among first-order iterative methods, delineating the fundamental learnability limit across a broad spectrum of algorithms, including neural networks trained with gradient descent, which we discuss in this context.

**Bullet:** Studies weak recovery of the subspace of multi-index models with first-order iterative methods, in the proportional regime n = αd. >>> The abstract identifies a computational threshold α_c for "easy" directions and says α_c diverges for some "really hard" parity-like directions. <<< It also describes sequential, hierarchical learning when directions are coupled. It does not give a single sample count for an arbitrary model, and its results concern first-order methods, which are argued to be optimal via approximate message-passing.

label: supported
note: 

---

## item-02

**Title:** Escape dynamics and implicit bias of one-pass SGD in overparameterized quadratic networks

**Abstract:** We analyze the one-pass stochastic gradient descent dynamics of a two-layer neural network with quadratic activations in a teacher--student framework. In the high-dimensional regime, where the input dimension $N$ and the number of samples $M$ diverge at fixed ratio $α= M/N$, and for finite hidden widths $(p,p^*)$ of the student and teacher, respectively, we study the low-dimensional ordinary differential equations that govern the evolution of the student--teacher and student--student overlap matrices. We show that overparameterization ($p>p^*$) only modestly accelerates escape from a plateau of poor generalization by modifying the prefactor of the exponential decay of the loss. We then examine how unconstrained weight norms introduce a continuous rotational symmetry that results in a nontrivial manifold of zero-loss solutions for $p>1$. From this manifold the dynamics consistently selects the closest solution to the random initialization, as enforced by a conserved quantity in the ODEs governing the evolution of the overlaps. Finally, a Hessian analysis of the population-loss landscape confirms that the plateau and the solution manifold correspond to saddles with at least one negative eigenvalue and to marginal minima in the population-loss geometry, respectively.

**Bullet:** One-pass SGD on a two-layer quadratic network in a teacher-student framework with proportional scaling of sample count and dimension. >>> The abstract describes a plateau of poor generalization and states that overparameterization only modestly accelerates escape from it. <<< It also describes a manifold of zero-loss solutions, from which dynamics selects the solution closest to initialization. The rates are not stated.

label: supported
note: 

---

## item-03

**Title:** Generalization error of random features and kernel methods: hypercontractivity and kernel matrix concentration

**Abstract:** Consider the classical supervised learning problem: we are given data $(y_i,{\boldsymbol x}_i)$, $i\le n$, with $y_i$ a response and ${\boldsymbol x}_i\in {\mathcal X}$ a covariates vector, and try to learn a model $f:{\mathcal X}\to{\mathbb R}$ to predict future responses. Random features methods map the covariates vector ${\boldsymbol x}_i$ to a point ${\boldsymbol φ}({\boldsymbol x}_i)$ in a higher dimensional space ${\mathbb R}^N$, via a random featurization map ${\boldsymbol φ}$. We study the use of random features methods in conjunction with ridge regression in the feature space ${\mathbb R}^N$. This can be viewed as a finite-dimensional approximation of kernel ridge regression (KRR), or as a stylized model for neural networks in the so called lazy training regime. We define a class of problems satisfying certain spectral conditions on the underlying kernels, and a hypercontractivity assumption on the associated eigenfunctions. These conditions are verified by classical high-dimensional examples. Under these conditions, we prove a sharp characterization of the error of random features ridge regression. In particular, we address two fundamental questions: $(1)$~What is the generalization error of KRR? $(2)$~How big $N$ should be for the random features approximation to achieve the same error as KRR? In this setting, we prove that KRR is well approximated by a projection onto the top $\ell$ eigenfunctions of the kernel, where $\ell$ depends on the sample size $n$. We show that the test error of random features ridge regression is dominated by its approximation error and is larger than the error of KRR as long as $N\le n^{1-δ}$ for some $δ>0$. We characterize this gap. For $N\ge n^{1+δ}$, random features achieve the same error as the corresponding KRR, and further increasing $N$ does not lead to a significant change in test error.

**Bullet:** Random features ridge regression under spectral and hypercontractivity conditions on the kernel, compared with kernel ridge regression (KRR). The abstract gives a sharp error characterization. >>> Random features are worse than KRR when N ≤ n^(1-δ), and for N ≥ n^(1+δ) they match KRR, with no significant further gain from larger N. <<< The exact gap in the intermediate range is said to be characterized, but the abstract does not give it.

label: supported
note: the bullet never explains what are N and n; it seems supported though (here it's not about scaling, but about same error)

---

## item-04

**Title:** Kernel regression in high dimensions: Refined analysis beyond double descent

**Abstract:** In this paper, we provide a precise characterization of generalization properties of high dimensional kernel ridge regression across the under- and over-parameterized regimes, depending on whether the number of training data n exceeds the feature dimension d. By establishing a bias-variance decomposition of the expected excess risk, we show that, while the bias is (almost) independent of d and monotonically decreases with n, the variance depends on n, d and can be unimodal or monotonically decreasing under different regularization schemes. Our refined analysis goes beyond the double descent theory by showing that, depending on the data eigen-profile and the level of regularization, the kernel regression risk curve can be a double-descent-like, bell-shaped, or monotonic function of n. Experiments on synthetic and real data are conducted to support our theoretical findings.

**Bullet:** Studies kernel ridge regression in high dimensions with a bias-variance decomposition. >>> The abstract states that the variance depends on the regularization scheme and can be unimodal or monotonically decreasing in n under different regularization schemes. <<< The risk curve can be double-descent-like, bell-shaped, or monotonic depending on the data eigen-profile and regularization level. It does not give the peak's dependence on regularization strength directly.

label: supported
note: 

---

## item-05

**Title:** What Can ResNet Learn Efficiently, Going Beyond Kernels?

**Abstract:** How can neural networks such as ResNet efficiently learn CIFAR-10 with test accuracy more than 96%, while other methods, especially kernel methods, fall relatively behind? Can we more provide theoretical justifications for this gap? Recently, there is an influential line of work relating neural networks to kernels in the over-parameterized regime, proving they can learn certain concept class that is also learnable by kernels with similar test error. Yet, can neural networks provably learn some concept class BETTER than kernels? We answer this positively in the distribution-free setting. We prove neural networks can efficiently learn a notable class of functions, including those defined by three-layer residual networks with smooth activations, without any distributional assumption. At the same time, we prove there are simple functions in this class such that with the same number of training examples, the test error obtained by neural networks can be MUCH SMALLER than ANY kernel method, including neural tangent kernels (NTK). The main intuition is that multi-layer neural networks can implicitly perform hierarchical learning using different layers, which reduces the sample complexity comparing to "one-shot" learning algorithms such as kernel methods. In a follow-up work [2], this theory of hierarchical learning is further strengthened to incorporate the "backward feature correction" process when training deep networks. In the end, we also prove a computation complexity advantage of ResNet with respect to other learning methods including linear regression over arbitrary feature mappings.

**Bullet:** Studies neural networks, including three-layer residual networks with smooth activations, in the distribution-free setting. The abstract states that these networks can provably beat any kernel method, including NTK, on some functions with the same number of training examples. >>> It attributes the gain to hierarchical learning across layers, which reduces sample complexity relative to one-shot kernel learning. <<< Left open: the full characterization of the learnable class, which the abstract does not define precisely.

label: supported
note: unsure ("supported?")

---

## item-06

**Title:** Escape dynamics and implicit bias of one-pass SGD in overparameterized quadratic networks

**Abstract:** We analyze the one-pass stochastic gradient descent dynamics of a two-layer neural network with quadratic activations in a teacher--student framework. In the high-dimensional regime, where the input dimension $N$ and the number of samples $M$ diverge at fixed ratio $α= M/N$, and for finite hidden widths $(p,p^*)$ of the student and teacher, respectively, we study the low-dimensional ordinary differential equations that govern the evolution of the student--teacher and student--student overlap matrices. We show that overparameterization ($p>p^*$) only modestly accelerates escape from a plateau of poor generalization by modifying the prefactor of the exponential decay of the loss. We then examine how unconstrained weight norms introduce a continuous rotational symmetry that results in a nontrivial manifold of zero-loss solutions for $p>1$. From this manifold the dynamics consistently selects the closest solution to the random initialization, as enforced by a conserved quantity in the ODEs governing the evolution of the overlaps. Finally, a Hessian analysis of the population-loss landscape confirms that the plateau and the solution manifold correspond to saddles with at least one negative eigenvalue and to marginal minima in the population-loss geometry, respectively.

**Bullet:** >>> One-pass SGD on a two-layer quadratic network in a teacher-student framework with proportional scaling of sample count and dimension. <<< The abstract describes a plateau of poor generalization and states that overparameterization only modestly accelerates escape from it. It also describes a manifold of zero-loss solutions, from which dynamics selects the solution closest to initialization. The rates are not stated.

label: supported
note: 

---

## item-07

**Title:** Symmetry-Aware Feature Learning: A Polynomial Separation for Multi-Index Models

**Abstract:** We establish a polynomial sample complexity separation between symmetry-aware and symmetry-agnostic feature learning. We study growing-rank multi-index models with high-dimensional Gaussian covariates in $\mathbb{R}^d$ and $r=Θ(d^δ)$ teacher directions forming a cyclic symmetry orbit, where $0<δ<1/2$. We compare three ways of exploiting this structure: architectural weight sharing, data augmentation over the full symmetry group, and learning without access to the symmetry. In particular, we analyze a symmetry-tied convolutional network, an untied network, and the same untied network trained with full-group data augmentation, using spherical online SGD with correlation loss. For a class of polynomial links with information exponent $p\ge3$, we prove matching sample complexity bounds up to logarithmic factors: the tied and augmented learners achieve weak directional recovery in $\widetildeΘ(d^{p-1})$ samples, whereas the symmetry-agnostic learner requires $\widetildeΘ(rd^{p-1})$. For the pure quadratic Hermite link, the same separation holds for weak recovery of the teacher subspace, with sample complexities $\widetildeΘ(d)$ and $\widetildeΘ(rd)$, respectively. Thus, full-group data augmentation matches the sample efficiency of architectural weight sharing, and both provide a polynomial advantage over training without symmetry. For $p\ge3$, the proof reveals a two-stage mechanism: fluctuations at initialization select one direction in the teacher orbit, after which localized growth amplifies its overlap to the weak recovery scale while competing overlaps remain near their initialization scale.

**Bullet:** Studies single- and multi-index models with Gaussian covariates and r = Θ(d^δ) teacher directions in a cyclic symmetry orbit, with information exponent p ≥ 3. >>> The abstract gives weak-recovery sample complexities Θ̃(d^{p-1}) for symmetry-aware learners and Θ̃(r d^{p-1}) for symmetry-agnostic ones. <<< For the quadratic Hermite link the counts are Θ̃(d) and Θ̃(rd). This applies only to the symmetric setting and to weak recovery.

label: supported
note: unsure ("seems supported")

---

## item-08

**Title:** Adaptive Regularization for Random Features: A Neighboring Early-Stopping Rule with Oracle-Rate Guarantees

**Abstract:** Random feature methods provide a scalable approximation to kernel ridge regression (KRR), but the regularization parameter that yields the oracle learning rate depends on unknown smoothness and capacity parameters. In this work, we propose a neighboring early-stopping rule for adaptive regularization in KRR with random features (KRR-RF). The method uses a grid that is uniform in inverse regularization and compares only adjacent estimators, reducing the number of discrepancy comparisons relative to standard all-pairs Lepskii-type procedures. Both the neighboring discrepancy and its empirical complexity term can be computed directly in the random feature space, without constructing the exact kernel Gram matrix. We establish a high-probability comparison bound for neighboring KRR-RF estimators and show that, under standard source and capacity conditions together with suitable grid and random feature budget conditions, the selected estimator attains the oracle polynomial learning rate up to logarithmic factors. The result allows the regularization parameter to be selected without prior knowledge of the source and capacity exponents and covers both well-specified and partially misspecified regimes. Our analysis is based on an empirical random feature effective dimension that connects the observable stopping threshold with the population complexity of the random feature model. Simulation and real-data experiments illustrate the prediction performance and computational behavior of the proposed method in comparison with standard tuning procedures.

**Bullet:** >>> proves that, for random-feature KRR, an early-stopping rule attains the oracle polynomial learning rate under standard source and capacity conditions. <<< The abstract does not give the rate itself.

label: supported
note: unsure ("supported?")

---

## item-09

**Title:** Pruning is Optimal for Learning Sparse Features in High-Dimensions

**Abstract:** While it is commonly observed in practice that pruning networks to a certain level of sparsity can improve the quality of the features, a theoretical explanation of this phenomenon remains elusive. In this work, we investigate this by demonstrating that a broad class of statistical models can be optimally learned using pruned neural networks trained with gradient descent, in high-dimensions. We consider learning both single-index and multi-index models of the form $y = σ^*(\boldsymbol{V}^{\top} \boldsymbol{x}) + ε$, where $σ^*$ is a degree-$p$ polynomial, and $\boldsymbol{V} \in \mathbbm{R}^{d \times r}$ with $r \ll d$, is the matrix containing relevant model directions. We assume that $\boldsymbol{V}$ satisfies a certain $\ell_q$-sparsity condition for matrices and show that pruning neural networks proportional to the sparsity level of $\boldsymbol{V}$ improves their sample complexity compared to unpruned networks. Furthermore, we establish Correlational Statistical Query (CSQ) lower bounds in this setting, which take the sparsity level of $\boldsymbol{V}$ into account. We show that if the sparsity level of $\boldsymbol{V}$ exceeds a certain threshold, training pruned networks with a gradient descent algorithm achieves the sample complexity suggested by the CSQ lower bound. In the same scenario, however, our results imply that basis-independent methods such as models trained via standard gradient descent initialized with rotationally invariant random weights can provably achieve only suboptimal sample complexity.

**Bullet:** Studies single- and multi-index models with degree-p polynomial links and ℓ_q-sparse directions, learned by pruned networks trained with gradient descent. >>> The abstract states that pruning proportional to the sparsity improves sample complexity, that CSQ lower bounds account for sparsity, and that gradient descent attains the CSQ-suggested sample complexity above a sparsity threshold. <<< It does not give explicit sample counts in the abstract, and unpruned networks are described only as suboptimal.

label: supported
note: unsure. weird, because "CSQ lower bounds account for sparsity" is cryptic, what they say is that they found a new CSQ lower bound in the sparse setting

---

## item-10

**Title:** Deep Learning of Compositional Targets with Hierarchical Spectral Methods

**Abstract:** Why depth yields a computational advantage over shallow methods remains a central open question in learning theory. We study this question in a controlled high-dimensional Gaussian setting, focusing on compositional target functions. We analyze their learnability using an explicit three-layer fitting model trained via layer-wise spectral estimators. The target combines polynomial latent features with a scalar readout, and its compositional structure allows learning to proceed in stages. Recovering an intermediate representation reduces the problem to lower-degree spectral estimation tasks, as in multi-index models. Our analysis establishes Gaussian comparison bounds for projected moments when $0<\varepsilon<1/3$, and motivates separations in sample complexity between two- and three-layer learning strategies, conditional on a conjectured spectral recovery step.

**Bullet:** >>> Studies a Gaussian setting with compositional targets (polynomial latent features plus a scalar readout) learned by a three-layer model with layer-wise spectral estimators. <<< The abstract motivates sample complexity separations between two- and three-layer strategies for 0 < ε < 1/3, but only conditional on a conjectured spectral recovery step. Left open: whether that separation is proven, since the abstract says it rests on a conjecture.

label: supported
note: 

---

## item-11

**Title:** Error Bounds for Learning with Vector-Valued Random Features

**Abstract:** This paper provides a comprehensive error analysis of learning with vector-valued random features (RF). The theory is developed for RF ridge regression in a fully general infinite-dimensional input-output setting, but nonetheless applies to and improves existing finite-dimensional analyses. In contrast to comparable work in the literature, the approach proposed here relies on a direct analysis of the underlying risk functional and completely avoids the explicit RF ridge regression solution formula in terms of random matrices. This removes the need for concentration results in random matrix theory or their generalizations to random operators. The main results established in this paper include strong consistency of vector-valued RF estimators under model misspecification and minimax optimal convergence rates in the well-specified setting. The parameter complexity (number of random features) and sample complexity (number of labeled data) required to achieve such rates are comparable with Monte Carlo intuition and free from logarithmic factors.

**Bullet:** >>> Vector-valued random features ridge regression in infinite-dimensional input-output settings. <<< The abstract claims minimax optimal convergence rates in the well-specified case, with parameter complexity (number of random features) and sample complexity comparable to Monte Carlo intuition and free of logarithmic factors. It does not give an explicit feature count in terms of n, and it does not mention KRR, so it only partially bears on the question.

label: supported
note: although it works for finite dimensional too

---

## item-12

**Title:** Fundamental Limits of Weak Recovery with Applications to Phase Retrieval

**Abstract:** In phase retrieval we want to recover an unknown signal $\boldsymbol x\in\mathbb C^d$ from $n$ quadratic measurements of the form $y_i = |\langle{\boldsymbol a}_i,{\boldsymbol x}\rangle|^2+w_i$ where $\boldsymbol a_i\in \mathbb C^d$ are known sensing vectors and $w_i$ is measurement noise. We ask the following weak recovery question: what is the minimum number of measurements $n$ needed to produce an estimator $\hat{\boldsymbol x}(\boldsymbol y)$ that is positively correlated with the signal $\boldsymbol x$? We consider the case of Gaussian vectors $\boldsymbol a_i$. We prove that - in the high-dimensional limit - a sharp phase transition takes place, and we locate the threshold in the regime of vanishingly small noise. For $n\le d-o(d)$ no estimator can do significantly better than random and achieve a strictly positive correlation. For $n\ge d+o(d)$ a simple spectral estimator achieves a positive correlation. Surprisingly, numerical simulations with the same spectral estimator demonstrate promising performance with realistic sensing matrices. Spectral methods are used to initialize non-convex optimization algorithms in phase retrieval, and our approach can boost the performance in this setting as well. Our impossibility result is based on classical information-theory arguments. The spectral algorithm computes the leading eigenvector of a weighted empirical covariance matrix. We obtain a sharp characterization of the spectral properties of this random matrix using tools from free probability and generalizing a recent result by Lu and Li. Both the upper and lower bound generalize beyond phase retrieval to measurements $y_i$ produced according to a generalized linear model. As a byproduct of our analysis, we compare the threshold of the proposed spectral method with that of a message passing algorithm.

**Bullet:** >>> Weak recovery for phase retrieval with Gaussian sensing vectors and complex signals in C^d. <<< The abstract gives a sharp statistical threshold at n = d: no estimator does significantly better than random for n ≤ d − o(d), and a simple spectral estimator achieves positive correlation for n ≥ d + o(d). This covers the spectral (polynomial-time) side at the same ratio of 1. The abstract's setting is complex-valued, so it may not match the real-valued setting of [2608.01654].

label: supported
note: 

---

## item-13

**Title:** Benign Overfitting in Linear Regression

**Abstract:** The phenomenon of benign overfitting is one of the key mysteries uncovered by deep learning methodology: deep neural networks seem to predict well, even with a perfect fit to noisy training data. Motivated by this phenomenon, we consider when a perfect fit to training data in linear regression is compatible with accurate prediction. We give a characterization of linear regression problems for which the minimum norm interpolating prediction rule has near-optimal prediction accuracy. The characterization is in terms of two notions of the effective rank of the data covariance. It shows that overparameterization is essential for benign overfitting in this setting: the number of directions in parameter space that are unimportant for prediction must significantly exceed the sample size. By studying examples of data covariance properties that this characterization shows are required for benign overfitting, we find an important role for finite-dimensional data: the accuracy of the minimum norm interpolating prediction rule approaches the best possible accuracy for a much narrower range of properties of the data distribution when the data lies in an infinite dimensional space versus when the data lies in a finite dimensional space whose dimension grows faster than the sample size.

**Bullet:** studies minimum-norm interpolation in linear regression. >>> The abstract states that benign overfitting is characterized exactly by two notions of effective rank of the data covariance, and that overparameterization is essential: the number of unimportant directions must significantly exceed the sample size. <<< It also notes that the accuracy of the interpolant approaches the best possible for a narrower range of covariance properties when data is infinite-dimensional than when it is finite-dimensional with dimension growing faster than the sample size. The explicit rank conditions are not given in the abstract.

label: partly
note: yes overparam is essential for benign overfitting, but what is characterized by two notions is linear regression problems

---

## item-14

**Title:** Optimal Errors and Phase Transitions in High-Dimensional Generalized Linear Models

**Abstract:** Generalized linear models (GLMs) arise in high-dimensional machine learning, statistics, communications and signal processing. In this paper we analyze GLMs when the data matrix is random, as relevant in problems such as compressed sensing, error-correcting codes or benchmark models in neural networks. We evaluate the mutual information (or "free entropy") from which we deduce the Bayes-optimal estimation and generalization errors. Our analysis applies to the high-dimensional limit where both the number of samples and the dimension are large and their ratio is fixed. Non-rigorous predictions for the optimal errors existed for special cases of GLMs, e.g. for the perceptron, in the field of statistical physics based on the so-called replica method. Our present paper rigorously establishes those decades old conjectures and brings forward their algorithmic interpretation in terms of performance of the generalized approximate message-passing algorithm. Furthermore, we tightly characterize, for many learning problems, regions of parameters for which this algorithm achieves the optimal performance, and locate the associated sharp phase transitions separating learnable and non-learnable regions. We believe that this random version of GLMs can serve as a challenging benchmark for multi-purpose algorithms. This paper is divided in two parts that can be read independently: The first part (main part) presents the model and main results, discusses some applications and sketches the main ideas of the proof. The second part (supplementary informations) is much more detailed and provides more examples as well as all the proofs.

**Bullet:** Rigorous analysis of GLMs with random i.i.d.-type data matrices in the high-dimensional limit. >>> The abstract states that the Bayes-optimal errors are established and that GAMP achieves them. <<< It also says the authors "tightly characterize, for many learning problems, regions of parameters" where GAMP is optimal, and locate the sharp phase transitions. The abstract does not spell out those regions, so the precise condition is left to the main text.

label: supported
note: unsure. the sentence alone seems imprecise, as it says that GAMP achieves the Bayes-optimal errors, but right after the <<< it says, as in the abs, that there are regions in which they are reached. might pass as supported, even if the sentence alone is ambiguous

---

## item-15

**Title:** Survey on Algorithms for multi-index models

**Abstract:** We review the literature on algorithms for estimating the index space in a multi-index model. The primary focus is on computationally efficient (polynomial-time) algorithms in Gaussian space, the assumptions under which consistency is guaranteed by these methods, and their sample complexity. In many cases, a gap is observed between the sample complexity of the best known computationally efficient methods and the information-theoretical minimum. We also review algorithms based on estimating the span of gradients using nonparametric methods, and algorithms based on fitting neural networks using gradient descent

**Bullet:** >>> A survey of polynomial-time algorithms for index-space estimation in multi-index models under Gaussian inputs. <<< The abstract states that sample complexity is the main focus and that a gap is observed between the best known efficient methods and the information-theoretic minimum. It does not give the specific sample counts, which would be in the main text.

label: supported
note: 

---

## item-16

**Title:** The Implicit Bias of Benign Overfitting

**Abstract:** The phenomenon of benign overfitting, where a predictor perfectly fits noisy training data while attaining near-optimal expected loss, has received much attention in recent years, but still remains not fully understood beyond well-specified linear regression setups. In this paper, we provide several new results on when one can or cannot expect benign overfitting to occur, for both regression and classification tasks. We consider a prototypical and rather generic data model for benign overfitting of linear predictors, where an arbitrary input distribution of some fixed dimension $k$ is concatenated with a high-dimensional distribution. For linear regression which is not necessarily well-specified, we show that the minimum-norm interpolating predictor (that standard training methods converge to) is biased towards an inconsistent solution in general, hence benign overfitting will generally not occur. Moreover, we show how this can be extended beyond standard linear regression, by an argument proving how the existence of benign overfitting on some regression problems precludes its existence on other regression problems. We then turn to classification problems, and show that the situation there is much more favorable. Specifically, we prove that the max-margin predictor (to which standard training methods are known to converge in direction) is asymptotically biased towards minimizing a weighted \emph{squared hinge loss}. This allows us to reduce the question of benign overfitting in classification to the simpler question of whether this loss is a good surrogate for the misclassification error, and use it to show benign overfitting in some new settings.

**Bullet:** studies when benign overfitting can or cannot occur. >>> The abstract states that the minimum-norm interpolant is generally biased toward an inconsistent solution when the regression is not well-specified, so benign overfitting generally fails there. <<< It does not describe the covariance conditions under which it succeeds in that setting.

label: partly
note: the way it's written is ambiguous: the issue is not being well specified, but general; the setting is *not necessarily* well specified, so it can be well specified and the inconsistent solution still be there

---

## item-17

**Title:** Generalization error of random features and kernel methods: hypercontractivity and kernel matrix concentration

**Abstract:** Consider the classical supervised learning problem: we are given data $(y_i,{\boldsymbol x}_i)$, $i\le n$, with $y_i$ a response and ${\boldsymbol x}_i\in {\mathcal X}$ a covariates vector, and try to learn a model $f:{\mathcal X}\to{\mathbb R}$ to predict future responses. Random features methods map the covariates vector ${\boldsymbol x}_i$ to a point ${\boldsymbol φ}({\boldsymbol x}_i)$ in a higher dimensional space ${\mathbb R}^N$, via a random featurization map ${\boldsymbol φ}$. We study the use of random features methods in conjunction with ridge regression in the feature space ${\mathbb R}^N$. This can be viewed as a finite-dimensional approximation of kernel ridge regression (KRR), or as a stylized model for neural networks in the so called lazy training regime. We define a class of problems satisfying certain spectral conditions on the underlying kernels, and a hypercontractivity assumption on the associated eigenfunctions. These conditions are verified by classical high-dimensional examples. Under these conditions, we prove a sharp characterization of the error of random features ridge regression. In particular, we address two fundamental questions: $(1)$~What is the generalization error of KRR? $(2)$~How big $N$ should be for the random features approximation to achieve the same error as KRR? In this setting, we prove that KRR is well approximated by a projection onto the top $\ell$ eigenfunctions of the kernel, where $\ell$ depends on the sample size $n$. We show that the test error of random features ridge regression is dominated by its approximation error and is larger than the error of KRR as long as $N\le n^{1-δ}$ for some $δ>0$. We characterize this gap. For $N\ge n^{1+δ}$, random features achieve the same error as the corresponding KRR, and further increasing $N$ does not lead to a significant change in test error.

**Bullet:** >>> Random features ridge regression under spectral and hypercontractivity conditions on the kernel, compared with kernel ridge regression (KRR). <<< The abstract gives a sharp error characterization. Random features are worse than KRR when N ≤ n^(1-δ), and for N ≥ n^(1+δ) they match KRR, with no significant further gain from larger N. The exact gap in the intermediate range is said to be characterized, but the abstract does not give it.

label: supported
note: unsure ("seems supported"). hypercontractivity is on the eigenfunctions, not on the kernel per se, but the wording works for me I think

---

## item-18

**Title:** Sharper Guarantees for Learning Neural Network Classifiers with Gradient Methods

**Abstract:** In this paper, we study the data-dependent convergence and generalization behavior of gradient methods for neural networks with smooth activation. Our first result is a novel bound on the excess risk of deep networks trained by the logistic loss, via an alogirthmic stability analysis. Compared to previous works, our results improve upon the shortcomings of the well-established Rademacher complexity-based bounds. Importantly, the bounds we derive in this paper are tighter, hold even for neural networks of small width, do not scale unfavorably with width, are algorithm-dependent, and consequently capture the role of initialization on the sample complexity of gradient descent for deep nets. Specialized to noiseless data separable with margin $γ$ by neural tangent kernel (NTK) features of a network of width $Ω(\text{poly}(\log(n)))$, we show the test-error rate to be $e^{O(L)}/{γ^2 n}$, where $n$ is the training set size and $L$ denotes the number of hidden layers. This is an improvement in the test loss bound compared to previous works while maintaining the poly-logarithmic width conditions. We further investigate excess risk bounds for deep nets trained with noisy data, establishing that under a polynomial condition on the network width, gradient descent can achieve the optimal excess risk. Finally, we show that a large step-size significantly improves upon the NTK regime's results in classifying the XOR distribution. In particular, we show for a one-hidden-layer neural network of constant width $m$ with quadratic activation and standard Gaussian initialization that mini-batch SGD with linear sample complexity and with a large step-size $η=m$ reaches the perfect test accuracy after only $\ceil{\log(d)}$ iterations, where $d$ is the data dimension.

**Bullet:** >>> Deep networks with smooth activation trained with gradient methods, using algorithm-dependent stability bounds. <<< For noiseless data separable by NTK features, the abstract gives a test-error rate of e^{O(L)}/(γ² n). For a one-hidden-layer network of constant width with quadratic activation and Gaussian initialization, it shows that mini-batch SGD with linear sample complexity and large step size reaches perfect test accuracy in about log(d) iterations, on XOR-type data. The general bounds are for smooth activations, and the quadratic result is specific to the XOR setting.

label: supported
note: abs says algorithmic stability analysis, the bullet says algorithm-dependent stability bounds. is it the same? if so, supported

---

## item-19

**Title:** Double Descent in Quantum Kernel Ridge Regression

**Abstract:** Various classical machine learning models, including linear regression, kernel methods, and deep neural networks, exhibit double descent, in which the test risk peaks near the interpolation threshold and then decreases in the overparameterized regime. However, this phenomenon has received less attention in the quantum setting. In this work, we investigate the double descent phenomenon in quantum kernel ridge regression (QKRR). By applying deterministic equivalents from random matrix theory (RMT), we derive an asymptotic expression for the test risk of QKRR in the high-dimensional limit. Our analysis rigorously characterizes the interpolation peak and reveals how explicit regularization can effectively suppress it. We corroborate our theoretical results with numerical simulations, demonstrating close agreement even for finite-size quantum systems.

**Bullet:** >>> Studies double descent in quantum kernel ridge regression using deterministic equivalents in the high-dimensional limit. <<< The abstract states that explicit regularization effectively suppresses the interpolation peak. It does not quantify the dependence of the peak on the regularization strength.

label: supported
note: 

---

## item-20

**Title:** Learning a Single Index Model from Anisotropic Data with vanilla Stochastic Gradient Descent

**Abstract:** We investigate the problem of learning a Single Index Model (SIM)- a popular model for studying the ability of neural networks to learn features - from anisotropic Gaussian inputs by training a neuron using vanilla Stochastic Gradient Descent (SGD). While the isotropic case has been extensively studied, the anisotropic case has received less attention and the impact of the covariance matrix on the learning dynamics remains unclear. For instance, Mousavi-Hosseini et al. (2023b) proposed a spherical SGD that requires a separate estimation of the data covariance matrix, thereby oversimplifying the influence of covariance. In this study, we analyze the learning dynamics of vanilla SGD under the SIM with anisotropic input data, demonstrating that vanilla SGD automatically adapts to the data's covariance structure. Leveraging these results, we derive upper and lower bounds on the sample complexity using a notion of effective dimension that is determined by the structure of the covariance matrix instead of the input data dimension.

**Bullet:** Studies vanilla SGD for a single neuron learning a single-index model from anisotropic Gaussian inputs. >>> The abstract states that upper and lower bounds on sample complexity are derived using an effective dimension set by the covariance structure rather than the ambient dimension. <<< It does not state the bounds themselves, so the answer for the anisotropic case is left to the main text.

label: supported
note: 

---

## item-21

**Title:** Dyson Equation for Correlated Linearizations and Test Error of Random Features Regression

**Abstract:** This paper develops some theory of the Dyson equation for correlated linearizations and uses it to solve a problem on asymptotic deterministic equivalent for the test error in random features regression. The theory developed for the correlated Dyson equation includes existence-uniqueness, spectral support bounds, and stability properties. This theory is new for constructing deterministic equivalents for pseudo-resolvents of a class of linearizations with correlated entries. In the application, this theory is used to give a deterministic equivalent of the test error in random features ridge regression, in a proportional scaling regime, wherein we have conditioned on both training and test datasets.

**Bullet:** >>> Deterministic equivalent for the test error of random features ridge regression in a proportional scaling regime, conditioning on training and test data. <<< The abstract describes the theoretical tool but gives no feature-count threshold relative to KRR, so the answer is likely in the main text.

label: supported
note: unsure ("supported?"). it seems that the prop regime is in the application of the theory. although, this does not make the claim stronger but weaker, so supported should be ok

---

## item-22

**Title:** On the Asymptotic Learning Curves of Kernel Ridge Regression under Power-law Decay

**Abstract:** The widely observed 'benign overfitting phenomenon' in the neural network literature raises the challenge to the 'bias-variance trade-off' doctrine in the statistical learning theory. Since the generalization ability of the 'lazy trained' over-parametrized neural network can be well approximated by that of the neural tangent kernel regression, the curve of the excess risk (namely, the learning curve) of kernel ridge regression attracts increasing attention recently. However, most recent arguments on the learning curve are heuristic and are based on the 'Gaussian design' assumption. In this paper, under mild and more realistic assumptions, we rigorously provide a full characterization of the learning curve: elaborating the effect and the interplay of the choice of the regularization parameter, the source condition and the noise. In particular, our results suggest that the 'benign overfitting phenomenon' exists in very wide neural networks only when the noise level is small.

**Bullet:** >>> gives a full characterization of the KRR learning curve under power-law decay. <<< The abstract says the curve depends on the regularization parameter, the source condition and the noise, and that benign overfitting appears only when the noise is small. The explicit exponents are not stated.

label: supported
note: although the powlaw decay is only in the title

---

## item-23

**Title:** Streaming Bayesian inference: theoretical limits and mini-batch approximate message-passing

**Abstract:** In statistical learning for real-world large-scale data problems, one must often resort to "streaming" algorithms which operate sequentially on small batches of data. In this work, we present an analysis of the information-theoretic limits of mini-batch inference in the context of generalized linear models and low-rank matrix factorization. In a controlled Bayes-optimal setting, we characterize the optimal performance and phase transitions as a function of mini-batch size. We base part of our results on a detailed analysis of a mini-batch version of the approximate message-passing algorithm (Mini-AMP), which we introduce. Additionally, we show that this theoretical optimality carries over into real-data problems by illustrating that Mini-AMP is competitive with standard streaming algorithms for clustering.

**Bullet:** >>> Mini-batch AMP for Bayes-optimal GLM and low-rank matrix factorization inference. <<< The abstract states that the optimal performance and phase transitions are characterized as a function of mini-batch size, and that Mini-AMP is introduced in that setting. It does not state a general condition for when AMP attains the optimum.

label: supported
note: 

---

## item-24

**Title:** Decentralized Generalized Approximate Message-Passing for Tree-Structured Networks

**Abstract:** Decentralized generalized approximate message-passing (GAMP) is proposed for compressed sensing from distributed generalized linear measurements in a tree-structured network. Consensus propagation is used to realize average consensus required in GAMP via local communications between adjacent nodes. Decentralized GAMP is applicable to all tree-structured networks that do not necessarily have central nodes connected to all other nodes. State evolution is used to analyze the asymptotic dynamics of decentralized GAMP for zero-mean independent and identically distributed Gaussian sensing matrices. The state evolution recursion for decentralized GAMP is proved to have the same fixed points as that for centralized GAMP when homogeneous measurements with an identical dimension in all nodes are considered. Furthermore, existing long-memory proof strategy is used to prove that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to a fixed point. These results imply that the state evolution recursion for decentralized GAMP with the Bayes-optimal denoisers converges to the Bayes-optimal fixed point for the homogeneous measurements when the fixed point is unique. Numerical results for decentralized GAMP are presented in the cases of linear measurements and clipping. As examples of tree-structured networks, a one-dimensional chain and a tree with no central nodes are considered.

**Bullet:** Decentralized GAMP on tree-structured networks with i.i.d. Gaussian sensing matrices. >>> The abstract states that, with Bayes-optimal denoisers and homogeneous measurements, state evolution converges to the Bayes-optimal fixed point when that fixed point is unique. <<< Non-unique fixed points are not addressed.

label: supported
note: 

---

## item-25

**Title:** Understanding How Over-Parametrization Leads to Acceleration: A case of learning a single teacher neuron

**Abstract:** Over-parametrization has become a popular technique in deep learning. It is observed that by over-parametrization, a larger neural network needs a fewer training iterations than a smaller one to achieve a certain level of performance -- namely, over-parametrization leads to acceleration in optimization. However, despite that over-parametrization is widely used nowadays, little theory is available to explain the acceleration due to over-parametrization. In this paper, we propose understanding it by studying a simple problem first. Specifically, we consider the setting that there is a single teacher neuron with quadratic activation, where over-parametrization is realized by having multiple student neurons learn the data generated from the teacher neuron. We provably show that over-parametrization helps the iterate generated by gradient descent to enter the neighborhood of a global optimal solution that achieves zero testing error faster. On the other hand, we also point out an issue regarding the necessity of over-parametrization and study how the scaling of the output neurons affects the convergence time.

**Bullet:** Single teacher neuron with quadratic activation, learned by several student neurons under gradient descent. The abstract shows that overparameterization helps gradient descent reach the neighborhood of a global optimum that attains zero testing error faster. >>> It also notes that the scaling of output neurons affects convergence time. <<< The abstract is about optimization speed rather than a full generalization characterization.

label: supported
note: 

---

## item-26

**Title:** Phase retrieval in high dimensions: Statistical and computational phase transitions

**Abstract:** We consider the phase retrieval problem of reconstructing a $n$-dimensional real or complex signal $\mathbf{X}^{\star}$ from $m$ (possibly noisy) observations $Y_μ= | \sum_{i=1}^n Φ_{μi} X^{\star}_i/\sqrt{n}|$, for a large class of correlated real and complex random sensing matrices $\mathbfΦ$, in a high-dimensional setting where $m,n\to\infty$ while $α= m/n=Θ(1)$. First, we derive sharp asymptotics for the lowest possible estimation error achievable statistically and we unveil the existence of sharp phase transitions for the weak- and full-recovery thresholds as a function of the singular values of the matrix $\mathbfΦ$. This is achieved by providing a rigorous proof of a result first obtained by the replica method from statistical mechanics. In particular, the information-theoretic transition to perfect recovery for full-rank matrices appears at $α=1$ (real case) and $α=2$ (complex case). Secondly, we analyze the performance of the best-known polynomial time algorithm for this problem -- approximate message-passing -- establishing the existence of a statistical-to-algorithmic gap depending, again, on the spectral properties of $\mathbfΦ$. Our work provides an extensive classification of the statistical and algorithmic thresholds in high-dimensional phase retrieval for a broad class of random matrices.

**Bullet:** Statistical and AMP thresholds for phase retrieval with correlated real or complex random matrices. >>> The abstract gives sharp statistical weak- and full-recovery thresholds as functions of the singular values of the sensing matrix. <<< It states that the information-theoretic transition to perfect recovery for full-rank matrices is at α = 1 (real) and α = 2 (complex), and that AMP has a statistical-to-algorithmic gap. The abstract does not give the numerical weak-recovery threshold for the i.i.d. case or the AMP weak-recovery threshold, so the weak-recovery part of the question is not directly answered here.

label: supported
note: 

---

## item-27

**Title:** Interactive Learning of Single-Index Models via Stochastic Gradient Descent

**Abstract:** Stochastic gradient descent (SGD) is a cornerstone algorithm for high-dimensional optimization, renowned for its empirical successes. Recent theoretical advances have provided a deep understanding of how SGD enables feature learning in high-dimensional nonlinear models, most notably the \textit{single-index model} with i.i.d. data. In this work, we study the sequential learning problem for single-index models, also known as generalized linear bandits or ridge bandits, where SGD is a simple and natural solution, yet its learning dynamics remain largely unexplored. We show that, similar to the optimal interactive learner, SGD undergoes a distinct ``burn-in'' phase before entering the ``learning'' phase in this setting. Moreover, with an appropriately chosen learning rate schedule, a single SGD procedure simultaneously achieves near-optimal (or best-known) sample complexity and regret guarantees across both phases, for a broad class of link functions. Our results demonstrate that SGD remains highly competitive for learning single-index models under adaptive data.

**Bullet:** Studies SGD for single-index models in the sequential (bandit) setting, also called ridge or generalized linear bandits. >>> The abstract states that a single SGD run with a suitable learning-rate schedule achieves near-optimal (or best-known) sample complexity and regret for a broad class of link functions. <<< It does not state the sample-complexity rate in the abstract, which is presumably in the main text.

label: supported
note: unsure ("seems supported")

---

## item-28

**Title:** Double Descent in Quantum Kernel Ridge Regression

**Abstract:** Various classical machine learning models, including linear regression, kernel methods, and deep neural networks, exhibit double descent, in which the test risk peaks near the interpolation threshold and then decreases in the overparameterized regime. However, this phenomenon has received less attention in the quantum setting. In this work, we investigate the double descent phenomenon in quantum kernel ridge regression (QKRR). By applying deterministic equivalents from random matrix theory (RMT), we derive an asymptotic expression for the test risk of QKRR in the high-dimensional limit. Our analysis rigorously characterizes the interpolation peak and reveals how explicit regularization can effectively suppress it. We corroborate our theoretical results with numerical simulations, demonstrating close agreement even for finite-size quantum systems.

**Bullet:** Studies double descent in quantum kernel ridge regression using deterministic equivalents in the high-dimensional limit. >>> The abstract states that explicit regularization effectively suppresses the interpolation peak. <<< It does not quantify the dependence of the peak on the regularization strength.

label: supported
note: 

---

## item-29

**Title:** Learning Hierarchical Polynomials with Three-Layer Neural Networks

**Abstract:** We study the problem of learning hierarchical polynomials over the standard Gaussian distribution with three-layer neural networks. We specifically consider target functions of the form $h = g \circ p$ where $p : \mathbb{R}^d \rightarrow \mathbb{R}$ is a degree $k$ polynomial and $g: \mathbb{R} \rightarrow \mathbb{R}$ is a degree $q$ polynomial. This function class generalizes the single-index model, which corresponds to $k=1$, and is a natural class of functions possessing an underlying hierarchical structure. Our main result shows that for a large subclass of degree $k$ polynomials $p$, a three-layer neural network trained via layerwise gradient descent on the square loss learns the target $h$ up to vanishing test error in $\widetilde{\mathcal{O}}(d^k)$ samples and polynomial time. This is a strict improvement over kernel methods, which require $\widetilde Θ(d^{kq})$ samples, as well as existing guarantees for two-layer networks, which require the target function to be low-rank. Our result also generalizes prior works on three-layer neural networks, which were restricted to the case of $p$ being a quadratic. When $p$ is indeed a quadratic, we achieve the information-theoretically optimal sample complexity $\widetilde{\mathcal{O}}(d^2)$, which is an improvement over prior work~\citep{nichani2023provable} requiring a sample size of $\widetildeΘ(d^4)$. Our proof proceeds by showing that during the initial stage of training the network performs feature learning to recover the feature $p$ with $\widetilde{\mathcal{O}}(d^k)$ samples. This work demonstrates the ability of three-layer neural networks to learn complex features and as a result, learn a broad class of hierarchical functions.

**Bullet:** >>> Studies three-layer networks trained by layerwise gradient descent on targets h = g∘p, with p a degree-k polynomial and g a degree-q polynomial. <<< The abstract states that such a network learns h in about O~(d^k) samples, versus Θ~(d^{kq}) for kernel methods, and that two-layer guarantees require a low-rank target. For quadratic p it reports O~(d^2) samples, improving on prior O~(d^4). Left open: what "large subclass" of degree-k polynomials p is covered, and what excludes the rest.

label: supported
note: 

---

## item-30

**Title:** The Generative Leap: Sharp Sample Complexity for Efficiently Learning Gaussian Multi-Index Models

**Abstract:** In this work we consider generic Gaussian Multi-index models, in which the labels only depend on the (Gaussian) $d$-dimensional inputs through their projection onto a low-dimensional $r = O_d(1)$ subspace, and we study efficient agnostic estimation procedures for this hidden subspace. We introduce the \emph{generative leap} exponent $k^\star$, a natural extension of the generative exponent from [Damian et al.'24] to the multi-index setting. We first show that a sample complexity of $n=Θ(d^{1 \vee \k/2})$ is necessary in the class of algorithms captured by the Low-Degree-Polynomial framework. We then establish that this sample complexity is also sufficient, by giving an agnostic sequential estimation procedure (that is, requiring no prior knowledge of the multi-index model) based on a spectral U-statistic over appropriate Hermite tensors. We further compute the generative leap exponent for several examples including piecewise linear functions (deep ReLU networks with bias), and general deep neural networks (with $r$-dimensional first hidden layer).

**Bullet:** Studies agnostic estimation of the hidden subspace in generic Gaussian multi-index models with r = O_d(1) directions. >>> The abstract states that n = Θ(d^{max(1, k*/2)}) samples are necessary for Low-Degree-Polynomial algorithms and sufficient via a sequential spectral U-statistic over Hermite tensors, where k* is the generative leap exponent. <<< It also computes k* for piecewise linear functions and deep networks. It does not state whether the bound applies to all polynomial-time algorithms, and it does not give k* for a general link.

label: supported
note: 

---

## item-31

**Title:** Fundamental Limits of Weak Recovery with Applications to Phase Retrieval

**Abstract:** In phase retrieval we want to recover an unknown signal $\boldsymbol x\in\mathbb C^d$ from $n$ quadratic measurements of the form $y_i = |\langle{\boldsymbol a}_i,{\boldsymbol x}\rangle|^2+w_i$ where $\boldsymbol a_i\in \mathbb C^d$ are known sensing vectors and $w_i$ is measurement noise. We ask the following weak recovery question: what is the minimum number of measurements $n$ needed to produce an estimator $\hat{\boldsymbol x}(\boldsymbol y)$ that is positively correlated with the signal $\boldsymbol x$? We consider the case of Gaussian vectors $\boldsymbol a_i$. We prove that - in the high-dimensional limit - a sharp phase transition takes place, and we locate the threshold in the regime of vanishingly small noise. For $n\le d-o(d)$ no estimator can do significantly better than random and achieve a strictly positive correlation. For $n\ge d+o(d)$ a simple spectral estimator achieves a positive correlation. Surprisingly, numerical simulations with the same spectral estimator demonstrate promising performance with realistic sensing matrices. Spectral methods are used to initialize non-convex optimization algorithms in phase retrieval, and our approach can boost the performance in this setting as well. Our impossibility result is based on classical information-theory arguments. The spectral algorithm computes the leading eigenvector of a weighted empirical covariance matrix. We obtain a sharp characterization of the spectral properties of this random matrix using tools from free probability and generalizing a recent result by Lu and Li. Both the upper and lower bound generalize beyond phase retrieval to measurements $y_i$ produced according to a generalized linear model. As a byproduct of our analysis, we compare the threshold of the proposed spectral method with that of a message passing algorithm.

**Bullet:** Weak recovery for phase retrieval with Gaussian sensing vectors and complex signals in C^d. The abstract gives a sharp statistical threshold at n = d: no estimator does significantly better than random for n ≤ d − o(d), and a simple spectral estimator achieves positive correlation for n ≥ d + o(d). This covers the spectral (polynomial-time) side at the same ratio of 1. >>> The abstract's setting is complex-valued, so it may not match the real-valued setting of [2608.01654]. <<<

label: supported
note: the setting is indeed complex and a logical step suggests that it *may* not reach the one of the other paper it retrieved (the abs does not say it but it's logical)

---

## item-32

**Title:** Learning Hierarchical Polynomials of Multiple Nonlinear Features with Three-Layer Networks

**Abstract:** In deep learning theory, a critical question is to understand how neural networks learn hierarchical features. In this work, we study the learning of hierarchical polynomials of \textit{multiple nonlinear features} using three-layer neural networks. We examine a broad class of functions of the form $f^{\star}=g^{\star}\circ \bp$, where $\bp:\mathbb{R}^{d} \rightarrow \mathbb{R}^{r}$ represents multiple quadratic features with $r \ll d$ and $g^{\star}:\mathbb{R}^{r}\rightarrow \mathbb{R}$ is a polynomial of degree $p$. This can be viewed as a nonlinear generalization of the multi-index model \citep{damian2022neural}, and also an expansion upon previous work that focused only on a single nonlinear feature, i.e. $r = 1$ \citep{nichani2023provable,wang2023learning}. Our primary contribution shows that a three-layer neural network trained via layerwise gradient descent suffices for \begin{itemize}\item complete recovery of the space spanned by the nonlinear features \item efficient learning of the target function $f^{\star}=g^{\star}\circ \bp$ or transfer learning of $f=g\circ \bp$ with a different link function \end{itemize} within $\widetilde{\cO}(d^4)$ samples and polynomial time. For such hierarchical targets, our result substantially improves the sample complexity $Θ(d^{2p})$ of the kernel methods, demonstrating the power of efficient feature learning. It is important to highlight that{ our results leverage novel techniques and thus manage to go beyond all prior settings} such as single-index and multi-index models as well as models depending just on one nonlinear feature, contributing to a more comprehensive understanding of feature learning in deep learning.

**Bullet:** >>> Studies three-layer networks learning hierarchical polynomials g∘p, where p maps to r ≪ d quadratic features. <<< The abstract states that layerwise gradient descent recovers the span of the nonlinear features and learns the target within O~(d^4) samples and polynomial time, versus Θ(d^{2p}) for kernel methods. Left open: a quantitative two-layer sample complexity for this setting, and how the result depends on r.

label: supported
note: 

---

## item-33

**Title:** Bayes-optimal learning of an extensive-width neural network from quadratically many samples

**Abstract:** We consider the problem of learning a target function corresponding to a single hidden layer neural network, with a quadratic activation function after the first layer, and random weights. We consider the asymptotic limit where the input dimension and the network width are proportionally large. Recent work [Cui & al '23] established that linear regression provides Bayes-optimal test error to learn such a function when the number of available samples is only linear in the dimension. That work stressed the open challenge of theoretically analyzing the optimal test error in the more interesting regime where the number of samples is quadratic in the dimension. In this paper, we solve this challenge for quadratic activations and derive a closed-form expression for the Bayes-optimal test error. We also provide an algorithm, that we call GAMP-RIE, which combines approximate message passing with rotationally invariant matrix denoising, and that asymptotically achieves the optimal performance. Technically, our result is enabled by establishing a link with recent works on optimal denoising of extensive-rank matrices and on the ellipsoid fitting problem. We further show empirically that, in the absence of noise, randomly-initialized gradient descent seems to sample the space of weights, leading to zero training loss, and averaging over initialization leads to a test error equal to the Bayes-optimal one.

**Bullet:** Single hidden-layer networks with quadratic activation, random weights, and input dimension and width proportionally large. The abstract derives a closed-form expression for the Bayes-optimal test error when the sample count is quadratic in the dimension, and presents the GAMP-RIE algorithm that asymptotically achieves it. >>> It also reports that, without noise, randomly initialized gradient descent reaches zero training loss and that averaging over initialization gives the Bayes-optimal test error. <<< The abstract does not cover noisy labels or finite-size behavior.

label: supported
note: 

---

## item-34

**Title:** Phase retrieval in high dimensions: Statistical and computational phase transitions

**Abstract:** We consider the phase retrieval problem of reconstructing a $n$-dimensional real or complex signal $\mathbf{X}^{\star}$ from $m$ (possibly noisy) observations $Y_μ= | \sum_{i=1}^n Φ_{μi} X^{\star}_i/\sqrt{n}|$, for a large class of correlated real and complex random sensing matrices $\mathbfΦ$, in a high-dimensional setting where $m,n\to\infty$ while $α= m/n=Θ(1)$. First, we derive sharp asymptotics for the lowest possible estimation error achievable statistically and we unveil the existence of sharp phase transitions for the weak- and full-recovery thresholds as a function of the singular values of the matrix $\mathbfΦ$. This is achieved by providing a rigorous proof of a result first obtained by the replica method from statistical mechanics. In particular, the information-theoretic transition to perfect recovery for full-rank matrices appears at $α=1$ (real case) and $α=2$ (complex case). Secondly, we analyze the performance of the best-known polynomial time algorithm for this problem -- approximate message-passing -- establishing the existence of a statistical-to-algorithmic gap depending, again, on the spectral properties of $\mathbfΦ$. Our work provides an extensive classification of the statistical and algorithmic thresholds in high-dimensional phase retrieval for a broad class of random matrices.

**Bullet:** >>> Statistical and AMP thresholds for phase retrieval with correlated real or complex random matrices. <<< The abstract gives sharp statistical weak- and full-recovery thresholds as functions of the singular values of the sensing matrix. It states that the information-theoretic transition to perfect recovery for full-rank matrices is at α = 1 (real) and α = 2 (complex), and that AMP has a statistical-to-algorithmic gap. The abstract does not give the numerical weak-recovery threshold for the i.i.d. case or the AMP weak-recovery threshold, so the weak-recovery part of the question is not directly answered here.

label: supported
note: 

---

## item-35

**Title:** Benign Overfitting for General Norms and Distributions

**Abstract:** Understanding why predictors can generalize despite interpolating noisy training data is a central puzzle in machine learning. Most work on such "benign overfitting" studies minimum-2-norm linear regression, reflecting the inductive bias of gradient descent. However, modern optimizers such as Adam and Muon use non-Euclidean update geometries, favoring solutions associated with other norms. Analyzing regression for non-Euclidean norms is substantially more difficult, with known results essentially limited to Gaussians. In this paper, we develop a method to analyze benign overfitting in linear regression for general norms and general (sub-Gaussian) distributions. As a special case, we prove that minimum-p-norm interpolation with p>1 can benignly overfit even for non-Gaussian distributions, under suitable conditions. Perhaps surprisingly, for the 1-norm, benign overfitting does not hold in general for well-behaved (but non-Gaussian) distributions, showing that existing positive 1-norm results rely crucially on Gaussianity. Our proof analyzes the geometry of the dual optimization problem, using concentration and central limit tools to show it is approximately Euclidean in many high-dimensional cases.

**Bullet:** analyzes benign overfitting for general norms and sub-Gaussian distributions. >>> The abstract says that minimum-p-norm interpolation with p>1 can benignly overfit under suitable conditions, and that for the 1-norm it does not hold in general for non-Gaussian distributions. <<< The abstract does not specify the covariance conditions.

label: supported
note: 

---

## item-36

**Title:** Escape dynamics and implicit bias of one-pass SGD in overparameterized quadratic networks

**Abstract:** We analyze the one-pass stochastic gradient descent dynamics of a two-layer neural network with quadratic activations in a teacher--student framework. In the high-dimensional regime, where the input dimension $N$ and the number of samples $M$ diverge at fixed ratio $α= M/N$, and for finite hidden widths $(p,p^*)$ of the student and teacher, respectively, we study the low-dimensional ordinary differential equations that govern the evolution of the student--teacher and student--student overlap matrices. We show that overparameterization ($p>p^*$) only modestly accelerates escape from a plateau of poor generalization by modifying the prefactor of the exponential decay of the loss. We then examine how unconstrained weight norms introduce a continuous rotational symmetry that results in a nontrivial manifold of zero-loss solutions for $p>1$. From this manifold the dynamics consistently selects the closest solution to the random initialization, as enforced by a conserved quantity in the ODEs governing the evolution of the overlaps. Finally, a Hessian analysis of the population-loss landscape confirms that the plateau and the solution manifold correspond to saddles with at least one negative eigenvalue and to marginal minima in the population-loss geometry, respectively.

**Bullet:** One-pass SGD on a two-layer quadratic network in a teacher-student framework with proportional scaling of sample count and dimension. The abstract describes a plateau of poor generalization and states that overparameterization only modestly accelerates escape from it. >>> It also describes a manifold of zero-loss solutions, from which dynamics selects the solution closest to initialization. <<< The rates are not stated.

label: supported
note: missing details and setting in the claim, but supported

---

## item-37

**Title:** Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy

**Abstract:** We study kernel ridge regression under anisotropic Gaussian data, where the input covariance decays as a power law with exponent $α\geq 0$ for polynomial inner-product kernels. We derive asymptotically sharp expressions for the kernel spectrum and the generalization error in the polynomial high-dimensional regime $n=Θ(d^κ)$, revealing how anisotropy reshapes the learning curves. For weak anisotropy ($0<α<1$), the problem remains effectively high-dimensional and retains some features of the isotropic case, while departing from it in others: the variance still peaks at integer sample complexities $κ\in\mathbb{N}$, but these peaks are progressively damped as $α$ grows; meanwhile, for targets strongly aligned with the data's principal directions, the bias drops at fractional sample complexities, decoupling the bias transitions from the interpolation peaks. For strong anisotropy ($α> 1$), the effective dimension of the problem is constant, and the variance stops depending on sample size altogether, plateauing under ridgeless interpolation or vanishing at an explicit rate under fixed ridge penalty. The bias undergoes a sharp transition governed by the target's decay rate: below a threshold, learning is abrupt rather than gradual; above it, the bias decays as a power law that recovers the classical source and capacity rates. We finally specialize these results to single-index targets, showing how the alignment of the index with the data's principal directions determines the effect of anisotropy on learning. Together, our results clarify how the input geometry shapes the kernel features and fundamentally impacts its generalization properties.

**Bullet:** >>> studies KRR under power-law anisotropic inputs and gives sharp asymptotics for the bias and variance. <<< The abstract states that the bias decays as a power law that recovers the classical source and capacity rates above a threshold set by the target's decay rate. The variance behaviour depends on the anisotropy exponent. This is a specialised setting (polynomial kernels, high-dimensional regime), so it may not generalize directly.

label: supported
note: 

---

## item-38

**Title:** Phase retrieval in high dimensions: Statistical and computational phase transitions

**Abstract:** We consider the phase retrieval problem of reconstructing a $n$-dimensional real or complex signal $\mathbf{X}^{\star}$ from $m$ (possibly noisy) observations $Y_μ= | \sum_{i=1}^n Φ_{μi} X^{\star}_i/\sqrt{n}|$, for a large class of correlated real and complex random sensing matrices $\mathbfΦ$, in a high-dimensional setting where $m,n\to\infty$ while $α= m/n=Θ(1)$. First, we derive sharp asymptotics for the lowest possible estimation error achievable statistically and we unveil the existence of sharp phase transitions for the weak- and full-recovery thresholds as a function of the singular values of the matrix $\mathbfΦ$. This is achieved by providing a rigorous proof of a result first obtained by the replica method from statistical mechanics. In particular, the information-theoretic transition to perfect recovery for full-rank matrices appears at $α=1$ (real case) and $α=2$ (complex case). Secondly, we analyze the performance of the best-known polynomial time algorithm for this problem -- approximate message-passing -- establishing the existence of a statistical-to-algorithmic gap depending, again, on the spectral properties of $\mathbfΦ$. Our work provides an extensive classification of the statistical and algorithmic thresholds in high-dimensional phase retrieval for a broad class of random matrices.

**Bullet:** Statistical and AMP thresholds for phase retrieval with correlated real or complex random matrices. The abstract gives sharp statistical weak- and full-recovery thresholds as functions of the singular values of the sensing matrix. >>> It states that the information-theoretic transition to perfect recovery for full-rank matrices is at α = 1 (real) and α = 2 (complex), and that AMP has a statistical-to-algorithmic gap. <<< The abstract does not give the numerical weak-recovery threshold for the i.i.d. case or the AMP weak-recovery threshold, so the weak-recovery part of the question is not directly answered here.

label: supported
note: 

---

## item-39

**Title:** Incorporating priors in learning: a random matrix study under a teacher-student framework

**Abstract:** Regularized linear regression is central to machine learning, yet its high-dimensional behavior with informative priors remains poorly understood. We provide the first exact asymptotic characterization of training and test risks for maximum a posteriori (MAP) regression with Gaussian priors centered at a domain-informed initialization. Our framework unifies ridge regression, least squares, and prior-informed estimators, and -- using random matrix theory -- yields closed-form risk formulas that expose the bias-variance-prior tradeoff, explain double descent, and quantify prior mismatch. We also identify a closed-form minimizer of test risk, enabling a simple estimator of the optimal regularization parameter. Simulations confirm the theory with high accuracy. By connecting Bayesian priors, classical regularization, and modern asymptotics, our results provide both conceptual clarity and practical guidance for learning with structured prior knowledge.

**Bullet:** Studies MAP regression with Gaussian priors in a random matrix teacher-student setting. >>> The abstract states that the closed-form risk formulas explain double descent and that a closed-form minimizer of test risk gives the optimal regularization parameter. <<< It does not describe the peak value at other regularization strengths.

label: supported
note: 

---

## item-40

**Title:** Learning between the peaks: sharp asymptotics for kernel ridge regression under power-law anisotropy

**Abstract:** We study kernel ridge regression under anisotropic Gaussian data, where the input covariance decays as a power law with exponent $α\geq 0$ for polynomial inner-product kernels. We derive asymptotically sharp expressions for the kernel spectrum and the generalization error in the polynomial high-dimensional regime $n=Θ(d^κ)$, revealing how anisotropy reshapes the learning curves. For weak anisotropy ($0<α<1$), the problem remains effectively high-dimensional and retains some features of the isotropic case, while departing from it in others: the variance still peaks at integer sample complexities $κ\in\mathbb{N}$, but these peaks are progressively damped as $α$ grows; meanwhile, for targets strongly aligned with the data's principal directions, the bias drops at fractional sample complexities, decoupling the bias transitions from the interpolation peaks. For strong anisotropy ($α> 1$), the effective dimension of the problem is constant, and the variance stops depending on sample size altogether, plateauing under ridgeless interpolation or vanishing at an explicit rate under fixed ridge penalty. The bias undergoes a sharp transition governed by the target's decay rate: below a threshold, learning is abrupt rather than gradual; above it, the bias decays as a power law that recovers the classical source and capacity rates. We finally specialize these results to single-index targets, showing how the alignment of the index with the data's principal directions determines the effect of anisotropy on learning. Together, our results clarify how the input geometry shapes the kernel features and fundamentally impacts its generalization properties.

**Bullet:** studies KRR under power-law anisotropic inputs and gives sharp asymptotics for the bias and variance. >>> The abstract states that the bias decays as a power law that recovers the classical source and capacity rates above a threshold set by the target's decay rate. <<< The variance behaviour depends on the anisotropy exponent. This is a specialised setting (polynomial kernels, high-dimensional regime), so it may not generalize directly.

label: supported
note: 

---

## item-41

**Title:** Neural Networks Efficiently Learn Low-Dimensional Representations with SGD

**Abstract:** We study the problem of training a two-layer neural network (NN) of arbitrary width using stochastic gradient descent (SGD) where the input $\boldsymbol{x}\in \mathbb{R}^d$ is Gaussian and the target $y \in \mathbb{R}$ follows a multiple-index model, i.e., $y=g(\langle\boldsymbol{u_1},\boldsymbol{x}\rangle,...,\langle\boldsymbol{u_k},\boldsymbol{x}\rangle)$ with a noisy link function $g$. We prove that the first-layer weights of the NN converge to the $k$-dimensional principal subspace spanned by the vectors $\boldsymbol{u_1},...,\boldsymbol{u_k}$ of the true model, when online SGD with weight decay is used for training. This phenomenon has several important consequences when $k \ll d$. First, by employing uniform convergence on this smaller subspace, we establish a generalization error bound of $O(\sqrt{{kd}/{T}})$ after $T$ iterations of SGD, which is independent of the width of the NN. We further demonstrate that, SGD-trained ReLU NNs can learn a single-index target of the form $y=f(\langle\boldsymbol{u},\boldsymbol{x}\rangle) + ε$ by recovering the principal direction, with a sample complexity linear in $d$ (up to log factors), where $f$ is a monotonic function with at most polynomial growth, and $ε$ is the noise. This is in contrast to the known $d^{Ω(p)}$ sample requirement to learn any degree $p$ polynomial in the kernel regime, and it shows that NNs trained with SGD can outperform the neural tangent kernel at initialization. Finally, we also provide compressibility guarantees for NNs using the approximate low-rank structure produced by SGD.

**Bullet:** Studies online SGD with weight decay on a two-layer ReLU network, where the target is a single-index model with a monotone link of polynomial growth and additive noise. >>> The abstract states that SGD recovers the principal direction with sample complexity linear in d, up to log factors. <<< This is for a network rather than a plain single neuron, and the abstract does not give the constants or the dependence on noise.

label: supported
note: 

---

## item-42

**Title:** Lepskii Principle for Distributed Kernel Ridge Regression

**Abstract:** Parameter selection without communicating local data is quite challenging in distributed learning, exhibing an inconsistency between theoretical analysis and practical application of it in tackling distributively stored data. Motivated by the recently developed Lepskii principle and non-privacy communication protocol for kernel learning, we propose a Lepskii principle to equip distributed kernel ridge regression (DKRR) and consequently develop an adaptive DKRR with Lepskii principle (Lep-AdaDKRR for short) by using a double weighted averaging synthesization scheme. We deduce optimal learning rates for Lep-AdaDKRR and theoretically show that Lep-AdaDKRR succeeds in adapting to the regularity of regression functions, effective dimension decaying rate of kernels and different metrics of generalization, which fills the gap of the mentioned inconsistency between theory and application.

**Bullet:** >>> gives optimal learning rates for distributed KRR that adapt to the regularity of the regression function and the effective dimension decay rate of the kernel. <<< The abstract does not state the rates. This is a distributed setting, so it is less directly on point.

label: supported
note: 

---

## item-43

**Title:** Ridge interpolators in correlated factor regression models -- exact risk analysis

**Abstract:** We consider correlated \emph{factor} regression models (FRM) and analyze the performance of classical ridge interpolators. Utilizing powerful \emph{Random Duality Theory} (RDT) mathematical engine, we obtain \emph{precise} closed form characterizations of the underlying optimization problems and all associated optimizing quantities. In particular, we provide \emph{excess prediction risk} characterizations that clearly show the dependence on all key model parameters, covariance matrices, loadings, and dimensions. As a function of the over-parametrization ratio, the generalized least squares (GLS) risk also exhibits the well known \emph{double-descent} (non-monotonic) behavior. Similarly to the classical linear regression models (LRM), we demonstrate that such FRM phenomenon can be smoothened out by the optimally tuned ridge regularization. The theoretical results are supplemented by numerical simulations and an excellent agrement between the two is observed. Moreover, we note that ``ridge smootenhing'' is often of limited effect already for over-parametrization ratios above $5$ and of virtually no effect for those above $10$. This solidifies the notion that one of the recently most popular neural networks paradigms -- \emph{zero-training (interpolating) generalizes well} -- enjoys wider applicability, including the one within the FRM estimation/prediction context.

**Bullet:** >>> Studies ridge interpolators in correlated factor regression models with exact risk characterization. <<< The abstract states that double descent can be smoothed out by optimally tuned ridge regularization, and that this smoothing is of limited effect for large over-parametrization ratios. The peak's dependence on regularization strength is not given.

label: supported
note: 

---

## item-44

**Title:** Full-Batch Gradient Descent Outperforms One-Pass SGD: Sample Complexity Separation in Single-Index Learning

**Abstract:** It is folklore that reusing training data more than once can improve the statistical efficiency of gradient-based learning. While this phenomenon has been extensively studied in linear regression, the benefit of multi-pass gradient descent (GD, which reuses all the data) over one-pass stochastic gradient descent (online SGD, which uses each data point only once) is not well-understood in nonlinear and non-convex settings, except for a loss modification mechanism achieved by the first two passes on the data. In this work, we consider learning a $d$-dimensional single-index model with a quadratic activation, for which it is known that one-pass SGD requires $n\gtrsim d\log d$ samples to achieve weak recovery. We first show that this $\log d$ factor in the sample complexity persists for full-batch spherical GD on the correlation loss; however, by simply truncating the activation, full-batch GD exhibits a favorable optimization landscape at $n \simeq d$ samples, thereby outperforming one-pass SGD (with the same activation) in statistical efficiency. We complement this result with a trajectory analysis of full-batch GD on the squared loss from small initialization, showing that $n \gtrsim d$ samples and $T \gtrsim\log d$ gradient steps suffice to achieve strong (exact) recovery.

**Bullet:** Studies a d-dimensional single-index model with quadratic activation. >>> The abstract states that one-pass online SGD needs n ≳ d log d samples for weak recovery, and that the log d factor persists for full-batch spherical GD on the correlation loss. <<< It also states that full-batch GD on the squared loss, with a truncated activation, achieves strong recovery with n ≳ d samples and T ≳ log d steps. It does not give the SGD sample complexity for other activations or link functions.

label: supported
note: the first part of the claim comes from "it is known", so previous work, but it's true that the "abstract states" it

---

## item-45

**Title:** Interactive Learning of Single-Index Models via Stochastic Gradient Descent

**Abstract:** Stochastic gradient descent (SGD) is a cornerstone algorithm for high-dimensional optimization, renowned for its empirical successes. Recent theoretical advances have provided a deep understanding of how SGD enables feature learning in high-dimensional nonlinear models, most notably the \textit{single-index model} with i.i.d. data. In this work, we study the sequential learning problem for single-index models, also known as generalized linear bandits or ridge bandits, where SGD is a simple and natural solution, yet its learning dynamics remain largely unexplored. We show that, similar to the optimal interactive learner, SGD undergoes a distinct ``burn-in'' phase before entering the ``learning'' phase in this setting. Moreover, with an appropriately chosen learning rate schedule, a single SGD procedure simultaneously achieves near-optimal (or best-known) sample complexity and regret guarantees across both phases, for a broad class of link functions. Our results demonstrate that SGD remains highly competitive for learning single-index models under adaptive data.

**Bullet:** >>> Studies SGD for single-index models in the sequential (bandit) setting, also called ridge or generalized linear bandits. <<< The abstract states that a single SGD run with a suitable learning-rate schedule achieves near-optimal (or best-known) sample complexity and regret for a broad class of link functions. It does not state the sample-complexity rate in the abstract, which is presumably in the main text.

label: supported
note: 

---

## item-46

**Title:** Provable Guarantees for Nonlinear Feature Learning in Three-Layer Neural Networks

**Abstract:** One of the central questions in the theory of deep learning is to understand how neural networks learn hierarchical features. The ability of deep networks to extract salient features is crucial to both their outstanding generalization ability and the modern deep learning paradigm of pretraining and finetuneing. However, this feature learning process remains poorly understood from a theoretical perspective, with existing analyses largely restricted to two-layer networks. In this work we show that three-layer neural networks have provably richer feature learning capabilities than two-layer networks. We analyze the features learned by a three-layer network trained with layer-wise gradient descent, and present a general purpose theorem which upper bounds the sample complexity and width needed to achieve low test error when the target has specific hierarchical structure. We instantiate our framework in specific statistical learning settings -- single-index models and functions of quadratic features -- and show that in the latter setting three-layer networks obtain a sample complexity improvement over all existing guarantees for two-layer networks. Crucially, this sample complexity improvement relies on the ability of three-layer networks to efficiently learn nonlinear features. We then establish a concrete optimization-based depth separation by constructing a function which is efficiently learnable via gradient descent on a three-layer network, yet cannot be learned efficiently by a two-layer network. Our work makes progress towards understanding the provable benefit of three-layer neural networks over two-layer networks in the feature learning regime.

**Bullet:** >>> Studies three-layer networks trained with layer-wise gradient descent on hierarchical targets, instantiated for single-index models and functions of quadratic features. <<< The abstract states that three-layer networks obtain a sample complexity improvement over existing two-layer guarantees in the quadratic-feature setting, and that this comes from learning nonlinear features. It also gives an optimization-based depth separation: a function learnable by gradient descent on a three-layer network but not efficiently by a two-layer network. Left open: the general upper-bound theorem's conditions, which are not given in the abstract.

label: 
note: 

---

## item-47

**Title:** Optimal Errors and Phase Transitions in High-Dimensional Generalized Linear Models

**Abstract:** Generalized linear models (GLMs) arise in high-dimensional machine learning, statistics, communications and signal processing. In this paper we analyze GLMs when the data matrix is random, as relevant in problems such as compressed sensing, error-correcting codes or benchmark models in neural networks. We evaluate the mutual information (or "free entropy") from which we deduce the Bayes-optimal estimation and generalization errors. Our analysis applies to the high-dimensional limit where both the number of samples and the dimension are large and their ratio is fixed. Non-rigorous predictions for the optimal errors existed for special cases of GLMs, e.g. for the perceptron, in the field of statistical physics based on the so-called replica method. Our present paper rigorously establishes those decades old conjectures and brings forward their algorithmic interpretation in terms of performance of the generalized approximate message-passing algorithm. Furthermore, we tightly characterize, for many learning problems, regions of parameters for which this algorithm achieves the optimal performance, and locate the associated sharp phase transitions separating learnable and non-learnable regions. We believe that this random version of GLMs can serve as a challenging benchmark for multi-purpose algorithms. This paper is divided in two parts that can be read independently: The first part (main part) presents the model and main results, discusses some applications and sketches the main ideas of the proof. The second part (supplementary informations) is much more detailed and provides more examples as well as all the proofs.

**Bullet:** >>> Rigorous analysis of GLMs with random i.i.d.-type data matrices in the high-dimensional limit. <<< The abstract states that the Bayes-optimal errors are established and that GAMP achieves them. It also says the authors "tightly characterize, for many learning problems, regions of parameters" where GAMP is optimal, and locate the sharp phase transitions. The abstract does not spell out those regions, so the precise condition is left to the main text.

label: 
note: 

---

## item-48

**Title:** Generalization Properties of Learning with Random Features

**Abstract:** We study the generalization properties of ridge regression with random features in the statistical learning framework. We show for the first time that $O(1/\sqrt{n})$ learning bounds can be achieved with only $O(\sqrt{n}\log n)$ random features rather than $O({n})$ as suggested by previous results. Further, we prove faster learning rates and show that they might require more random features, unless they are sampled according to a possibly problem dependent distribution. Our results shed light on the statistical computational trade-offs in large scale kernelized learning, showing the potential effectiveness of random features in reducing the computational complexity while keeping optimal generalization properties.

**Bullet:** >>> Ridge regression with random features in the statistical learning framework. <<< The abstract states that O(1/√n) bounds hold with only O(√n log n) random features rather than O(n). It also says faster learning rates may require more features, unless features are sampled from a problem-dependent distribution. The abstract does not explicitly compare against KRR's error, so the match with KRR is implied rather than stated.

label: 
note: 

---

## item-49

**Title:** Fundamental computational limits of weak learnability in high-dimensional multi-index models

**Abstract:** Multi-index models - functions which only depend on the covariates through a non-linear transformation of their projection on a subspace - are a useful benchmark for investigating feature learning with neural nets. This paper examines the theoretical boundaries of efficient learnability in this hypothesis class, focusing on the minimum sample complexity required for weakly recovering their low-dimensional structure with first-order iterative algorithms, in the high-dimensional regime where the number of samples $n\!=\!αd$ is proportional to the covariate dimension $d$. Our findings unfold in three parts: (i) we identify under which conditions a trivial subspace can be learned with a single step of a first-order algorithm for any $α\!>\!0$; (ii) if the trivial subspace is empty, we provide necessary and sufficient conditions for the existence of an easy subspace where directions that can be learned only above a certain sample complexity $α\!>\!α_c$, where $α_{c}$ marks a computational phase transition. In a limited but interesting set of really hard directions -- akin to the parity problem -- $α_c$ is found to diverge. Finally, (iii) we show that interactions between different directions can result in an intricate hierarchical learning phenomenon, where directions can be learned sequentially when coupled to easier ones. We discuss in detail the grand staircase picture associated to these functions (and contrast it with the original staircase one). Our theory builds on the optimality of approximate message-passing among first-order iterative methods, delineating the fundamental learnability limit across a broad spectrum of algorithms, including neural networks trained with gradient descent, which we discuss in this context.

**Bullet:** Studies weak recovery of the subspace of multi-index models with first-order iterative methods, in the proportional regime n = αd. The abstract identifies a computational threshold α_c for "easy" directions and says α_c diverges for some "really hard" parity-like directions. >>> It also describes sequential, hierarchical learning when directions are coupled. <<< It does not give a single sample count for an arbitrary model, and its results concern first-order methods, which are argued to be optimal via approximate message-passing.

label: 
note: 

---

## item-50

**Title:** Full-Batch Gradient Descent Outperforms One-Pass SGD: Sample Complexity Separation in Single-Index Learning

**Abstract:** It is folklore that reusing training data more than once can improve the statistical efficiency of gradient-based learning. While this phenomenon has been extensively studied in linear regression, the benefit of multi-pass gradient descent (GD, which reuses all the data) over one-pass stochastic gradient descent (online SGD, which uses each data point only once) is not well-understood in nonlinear and non-convex settings, except for a loss modification mechanism achieved by the first two passes on the data. In this work, we consider learning a $d$-dimensional single-index model with a quadratic activation, for which it is known that one-pass SGD requires $n\gtrsim d\log d$ samples to achieve weak recovery. We first show that this $\log d$ factor in the sample complexity persists for full-batch spherical GD on the correlation loss; however, by simply truncating the activation, full-batch GD exhibits a favorable optimization landscape at $n \simeq d$ samples, thereby outperforming one-pass SGD (with the same activation) in statistical efficiency. We complement this result with a trajectory analysis of full-batch GD on the squared loss from small initialization, showing that $n \gtrsim d$ samples and $T \gtrsim\log d$ gradient steps suffice to achieve strong (exact) recovery.

**Bullet:** Studies a d-dimensional single-index model with quadratic activation. The abstract states that one-pass online SGD needs n ≳ d log d samples for weak recovery, and that the log d factor persists for full-batch spherical GD on the correlation loss. >>> It also states that full-batch GD on the squared loss, with a truncated activation, achieves strong recovery with n ≳ d samples and T ≳ log d steps. <<< It does not give the SGD sample complexity for other activations or link functions.

label: 
note: 

---

## item-51

**Title:** Ridge interpolators in correlated factor regression models -- exact risk analysis

**Abstract:** We consider correlated \emph{factor} regression models (FRM) and analyze the performance of classical ridge interpolators. Utilizing powerful \emph{Random Duality Theory} (RDT) mathematical engine, we obtain \emph{precise} closed form characterizations of the underlying optimization problems and all associated optimizing quantities. In particular, we provide \emph{excess prediction risk} characterizations that clearly show the dependence on all key model parameters, covariance matrices, loadings, and dimensions. As a function of the over-parametrization ratio, the generalized least squares (GLS) risk also exhibits the well known \emph{double-descent} (non-monotonic) behavior. Similarly to the classical linear regression models (LRM), we demonstrate that such FRM phenomenon can be smoothened out by the optimally tuned ridge regularization. The theoretical results are supplemented by numerical simulations and an excellent agrement between the two is observed. Moreover, we note that ``ridge smootenhing'' is often of limited effect already for over-parametrization ratios above $5$ and of virtually no effect for those above $10$. This solidifies the notion that one of the recently most popular neural networks paradigms -- \emph{zero-training (interpolating) generalizes well} -- enjoys wider applicability, including the one within the FRM estimation/prediction context.

**Bullet:** Studies ridge interpolators in correlated factor regression models with exact risk characterization. >>> The abstract states that double descent can be smoothed out by optimally tuned ridge regularization, and that this smoothing is of limited effect for large over-parametrization ratios. <<< The peak's dependence on regularization strength is not given.

label: 
note: 

---

## item-52

**Title:** Benign overfitting without concentration

**Abstract:** We obtain a sufficient condition for benign overfitting of linear regression problem. Our result does not rely on concentration argument but on small-ball assumption and thus can holds in heavy-tailed case. The basic idea is to establish a coordinate small-ball estimate in terms of effective rank so that we can calibrate the balance of epsilon-Net and exponential probability. Our result indicates that benign overfitting is not depending on concentration property of the input vector. Finally, we discuss potential difficulties for benign overfitting beyond linear model and a benign overfitting result without truncated effective rank.

**Bullet:** gives a sufficient condition for benign overfitting in linear regression, stated through effective rank. >>> It uses a small-ball assumption instead of concentration, so it covers heavy-tailed inputs. <<< The abstract does not state the exact condition, and it says little about necessity.

label: 
note: 

---

## item-53

**Title:** Benign Overfitting in Linear Regression

**Abstract:** The phenomenon of benign overfitting is one of the key mysteries uncovered by deep learning methodology: deep neural networks seem to predict well, even with a perfect fit to noisy training data. Motivated by this phenomenon, we consider when a perfect fit to training data in linear regression is compatible with accurate prediction. We give a characterization of linear regression problems for which the minimum norm interpolating prediction rule has near-optimal prediction accuracy. The characterization is in terms of two notions of the effective rank of the data covariance. It shows that overparameterization is essential for benign overfitting in this setting: the number of directions in parameter space that are unimportant for prediction must significantly exceed the sample size. By studying examples of data covariance properties that this characterization shows are required for benign overfitting, we find an important role for finite-dimensional data: the accuracy of the minimum norm interpolating prediction rule approaches the best possible accuracy for a much narrower range of properties of the data distribution when the data lies in an infinite dimensional space versus when the data lies in a finite dimensional space whose dimension grows faster than the sample size.

**Bullet:** studies minimum-norm interpolation in linear regression. The abstract states that benign overfitting is characterized exactly by two notions of effective rank of the data covariance, and that overparameterization is essential: the number of unimportant directions must significantly exceed the sample size. >>> It also notes that the accuracy of the interpolant approaches the best possible for a narrower range of covariance properties when data is infinite-dimensional than when it is finite-dimensional with dimension growing faster than the sample size. <<< The explicit rank conditions are not given in the abstract.

label: 
note: 

---

## item-54

**Title:** Overparametrization bends the landscape: BBP transitions at initialization in simple Neural Networks

**Abstract:** High-dimensional non-convex loss landscapes play a central role in the theory of Machine Learning. Gaining insight into how these landscapes interact with gradient-based optimization methods, even in relatively simple models, can shed light on this enigmatic feature of neural networks. In this work, we will focus on a prototypical simple learning problem, which generalizes the Phase Retrieval inference problem by allowing the exploration of overparametrized settings. Using techniques from field theory, we analyze the spectrum of the Hessian at initialization and identify a Baik-Ben Arous-Péché (BBP) transition in the amount of data that separates regimes where the initialization is informative or uninformative about a planted signal of a teacher-student setup. Crucially, we demonstrate how overparameterization can bend the loss landscape, shifting the transition point, even reaching the information-theoretic weak-recovery threshold in the large overparameterization limit, while also altering its qualitative nature. We distinguish between continuous and discontinuous BBP transitions and support our analytical predictions with simulations, examining how they compare to the finite-N behavior. In the case of discontinuous BBP transitions strong finite-N corrections allow the retrieval of information at a signal-to-noise ratio (SNR) smaller than the predicted BBP transition. In these cases we provide estimates for a new lower SNR threshold that marks the point at which initialization becomes entirely uninformative.

**Bullet:** >>> Hessian spectrum at initialization for an overparametrized teacher-student model that generalizes phase retrieval. <<< The abstract mentions a BBP transition and says overparameterization can shift it toward the information-theoretic weak-recovery threshold in the large-overparameterization limit. It gives no numerical value for the threshold in the basic phase retrieval case, so it is only tangentially relevant.

label: 
note: 

---

## item-55

**Title:** Benign overfitting without concentration

**Abstract:** We obtain a sufficient condition for benign overfitting of linear regression problem. Our result does not rely on concentration argument but on small-ball assumption and thus can holds in heavy-tailed case. The basic idea is to establish a coordinate small-ball estimate in terms of effective rank so that we can calibrate the balance of epsilon-Net and exponential probability. Our result indicates that benign overfitting is not depending on concentration property of the input vector. Finally, we discuss potential difficulties for benign overfitting beyond linear model and a benign overfitting result without truncated effective rank.

**Bullet:** >>> gives a sufficient condition for benign overfitting in linear regression, stated through effective rank. <<< It uses a small-ball assumption instead of concentration, so it covers heavy-tailed inputs. The abstract does not state the exact condition, and it says little about necessity.

label: 
note: 

---

## item-56

**Title:** Generalization Properties of Learning with Random Features

**Abstract:** We study the generalization properties of ridge regression with random features in the statistical learning framework. We show for the first time that $O(1/\sqrt{n})$ learning bounds can be achieved with only $O(\sqrt{n}\log n)$ random features rather than $O({n})$ as suggested by previous results. Further, we prove faster learning rates and show that they might require more random features, unless they are sampled according to a possibly problem dependent distribution. Our results shed light on the statistical computational trade-offs in large scale kernelized learning, showing the potential effectiveness of random features in reducing the computational complexity while keeping optimal generalization properties.

**Bullet:** Ridge regression with random features in the statistical learning framework. >>> The abstract states that O(1/√n) bounds hold with only O(√n log n) random features rather than O(n). <<< It also says faster learning rates may require more features, unless features are sampled from a problem-dependent distribution. The abstract does not explicitly compare against KRR's error, so the match with KRR is implied rather than stated.

label: 
note: 

---

## item-57

**Title:** Deep Learning of Compositional Targets with Hierarchical Spectral Methods

**Abstract:** Why depth yields a computational advantage over shallow methods remains a central open question in learning theory. We study this question in a controlled high-dimensional Gaussian setting, focusing on compositional target functions. We analyze their learnability using an explicit three-layer fitting model trained via layer-wise spectral estimators. The target combines polynomial latent features with a scalar readout, and its compositional structure allows learning to proceed in stages. Recovering an intermediate representation reduces the problem to lower-degree spectral estimation tasks, as in multi-index models. Our analysis establishes Gaussian comparison bounds for projected moments when $0<\varepsilon<1/3$, and motivates separations in sample complexity between two- and three-layer learning strategies, conditional on a conjectured spectral recovery step.

**Bullet:** Studies a Gaussian setting with compositional targets (polynomial latent features plus a scalar readout) learned by a three-layer model with layer-wise spectral estimators. >>> The abstract motivates sample complexity separations between two- and three-layer strategies for 0 < ε < 1/3, but only conditional on a conjectured spectral recovery step. <<< Left open: whether that separation is proven, since the abstract says it rests on a conjecture.

label: 
note: 

---

## item-58

**Title:** Generalized Approximate Survey Propagation for High-Dimensional Estimation

**Abstract:** In Generalized Linear Estimation (GLE) problems, we seek to estimate a signal that is observed through a linear transform followed by a component-wise, possibly nonlinear and noisy, channel. In the Bayesian optimal setting, Generalized Approximate Message Passing (GAMP) is known to achieve optimal performance for GLE. However, its performance can significantly degrade whenever there is a mismatch between the assumed and the true generative model, a situation frequently encountered in practice. In this paper, we propose a new algorithm, named Generalized Approximate Survey Propagation (GASP), for solving GLE in the presence of prior or model mis-specifications. As a prototypical example, we consider the phase retrieval problem, where we show that GASP outperforms the corresponding GAMP, reducing the reconstruction threshold and, for certain choices of its parameters, approaching Bayesian optimal performance. Furthermore, we present a set of State Evolution equations that exactly characterize the dynamics of GASP in the high-dimensional limit.

**Bullet:** GAMP in generalized linear estimation. >>> The abstract states that GAMP is optimal in the Bayes-optimal setting but can degrade under model mismatch. <<< In that case the authors propose GASP, which approaches Bayes-optimal performance for certain parameter choices. The abstract does not give the general condition for optimality under mismatch.

label: 
note: 

---

## item-59

**Title:** Generalization Error Rates in Kernel Regression: The Crossover from the Noiseless to Noisy Regime

**Abstract:** In this manuscript we consider Kernel Ridge Regression (KRR) under the Gaussian design. Exponents for the decay of the excess generalization error of KRR have been reported in various works under the assumption of power-law decay of eigenvalues of the features co-variance. These decays were, however, provided for sizeably different setups, namely in the noiseless case with constant regularization and in the noisy optimally regularized case. Intermediary settings have been left substantially uncharted. In this work, we unify and extend this line of work, providing characterization of all regimes and excess error decay rates that can be observed in terms of the interplay of noise and regularization. In particular, we show the existence of a transition in the noisy setting between the noiseless exponents to its noisy values as the sample complexity is increased. Finally, we illustrate how this crossover can also be observed on real data sets.

**Bullet:** >>> works in the Gaussian design setting with power-law eigenvalue decay. <<< The abstract states that the excess-error decay exponent depends on the interplay of noise and regularization, with a transition from noiseless to noisy exponents as sample size grows. It does not list the exponent values.

label: 
note: 

---

## item-60

**Title:** Streaming Bayesian inference: theoretical limits and mini-batch approximate message-passing

**Abstract:** In statistical learning for real-world large-scale data problems, one must often resort to "streaming" algorithms which operate sequentially on small batches of data. In this work, we present an analysis of the information-theoretic limits of mini-batch inference in the context of generalized linear models and low-rank matrix factorization. In a controlled Bayes-optimal setting, we characterize the optimal performance and phase transitions as a function of mini-batch size. We base part of our results on a detailed analysis of a mini-batch version of the approximate message-passing algorithm (Mini-AMP), which we introduce. Additionally, we show that this theoretical optimality carries over into real-data problems by illustrating that Mini-AMP is competitive with standard streaming algorithms for clustering.

**Bullet:** Mini-batch AMP for Bayes-optimal GLM and low-rank matrix factorization inference. >>> The abstract states that the optimal performance and phase transitions are characterized as a function of mini-batch size, and that Mini-AMP is introduced in that setting. <<< It does not state a general condition for when AMP attains the optimum.

label: 
note: 
