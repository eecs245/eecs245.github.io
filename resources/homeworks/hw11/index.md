---
layout: page
title: "Homework 11: SVD and PCA"
description: "Homework 11: SVD and PCA problems."
nav_exclude: true
hide_footer_hr: true
---

{% raw %}

<script>
window.MathJax = {
  tex: {inlineMath: [['$', '$'], ['\\(', '\\)']]}
};
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js" async></script>

<style>
.main-content img {
  display: block;
  margin-left: auto;
  margin-right: auto;
}
.main-content p {
  margin-bottom: 1.15em;
}
.main-content .assignment-list > li {
  display: list-item;
}
.main-content .assignment-list > li::before {
  content: none;
}
.main-content ul.assignment-list {
  list-style-type: disc;
}
.assignment-pdf-button {
  font-size: 0.95rem;
  padding: 0.35rem 0.65rem;
}
.assignment-actions {
  align-items: center;
  display: flex;
  flex-wrap: wrap;
  gap: 0.55rem;
  margin: 0 0 1rem;
}
.math-display,
mjx-container[jax="CHTML"][display="true"] {
  max-width: 100%;
  overflow-x: auto;
  overflow-y: hidden;
}
.math-display {
  padding-bottom: 0.2rem;
}
.math-display mjx-container[jax="CHTML"][display="true"] {
  padding-bottom: 0.2rem;
}
.answer-blank {
  border-bottom: 1px solid currentColor;
  display: inline-block;
  min-width: 8rem;
  height: 1em;
  vertical-align: baseline;
}
.assignment-parts {
  margin: 1rem 0;
}
.assignment-part {
  column-gap: 0.55rem;
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr);
  margin-bottom: 1.05rem;
}
.assignment-part-label {
  font-weight: 600;
  text-align: right;
}
.assignment-part-content > :first-child {
  margin-top: 0;
}
.mc-options {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem 1.6rem;
  margin: 0.9rem 0 1.1rem;
}
.mc-option {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  white-space: nowrap;
}
.mc-bubble,
.mc-square {
  display: inline-block;
  flex: 0 0 auto;
  height: 0.95em;
  width: 0.95em;
  vertical-align: -0.12em;
}
.mc-bubble {
  border: 1.5px solid currentColor;
  border-radius: 50%;
}
.mc-square {
  border: 1.5px solid currentColor;
}
.mc-correct {
  background: currentColor;
}
.main-content table {
  font-size: 0.9rem;
  width: auto;
  max-width: 100%;
}
.main-content table th,
.main-content table td {
  padding: 0.35rem 0.5rem;
  white-space: nowrap;
}
/* Answer-choice matrices should size to their labels, not theme column minima. */
.main-content table.answer-choice-table th,
.main-content table.answer-choice-table td {
  min-width: 0;
  padding: 0.35rem 0.4rem;
}
.crossnumber-grid {
  display: grid;
  grid-template-columns: repeat(3, 2.4rem);
  grid-template-rows: repeat(3, 2.4rem);
  margin: 1rem auto;
  width: max-content;
}
.crossnumber-cell {
  align-items: center;
  border: 1.5px solid currentColor;
  display: flex;
  font-size: 1.1rem;
  justify-content: center;
  position: relative;
}
.crossnumber-label {
  font-size: 0.55rem;
  left: 0.15rem;
  line-height: 1;
  position: absolute;
  top: 0.15rem;
}
.crossnumber-missing {
  border: 0;
}
</style>

# Homework 11: SVD and PCA

**due** Sunday, December 13th, 2026 at 11:59PM Ann Arbor Time

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/homeworks/hw11/hw11.pdf" target="_blank">View as PDF ✏️</a>
</div>

{: .yellow }
<div markdown="1">
Submit your Problem 1 video link separately. For Problems 2 through 6, write your solutions by hand on paper or on a tablet and submit one PDF. Include the requested notebook screenshots for Problems 5e and 6 in that PDF. Do not type your written answers in LaTeX, Google Docs, or other document creation software. Homeworks are due to Pensive by 11:59PM on the due date. See the [syllabus](https://eecs245.org/syllabus/#homeworks) for details on the slip day policy.

Homework will be evaluated not only on the correctness of your answers, but on your ability to present your ideas clearly and logically. You should always explain and justify your conclusions, using sound reasoning. Your goal should be to convince the reader of your assertions. If a question does not require explanation, it will be explicitly stated.

Before proceeding, make sure you're familiar with the [collaboration policy](https://eecs245.org/syllabus/#homeworks).
</div>

---

## Problems

- [Problem 1: Homework 10 Concept Video](#problem-1-homework-10-concept-video-10-pts)
- [Problem 2: A Matrix with a Given Eigenspace](#problem-2-a-matrix-with-a-given-eigenspace-16-pts)
- [Problem 3: Rotations and Scaling](#problem-3-rotations-and-scaling-12-pts)
- [Problem 4: SVD Fundamentals](#problem-4-svd-fundamentals-20-pts)
- [Problem 5: Frobenius Norm and Low-Rank Approximation](#problem-5-frobenius-norm-and-low-rank-approximation-24-pts)
- [Problem 6: Principal Components Analysis](#problem-6-principal-components-analysis-18-pts)

---

Total Points: <span class="math-inline">\\(10 + 16 + 12 + 20 + 24 + 18 = 100\\)</span>

---

## Problem 1: Homework 10 Concept Video (10 pts)

Record a **2- to 5-minute video** answering **one** of the prompts below. These prompts are related to the ideas in [Homework 10](https://eecs245.org/resources/homeworks/hw10/).

<ol class="assignment-list" markdown="1" data-item-count="3" start="1" style="list-style-type: decimal;">
<li markdown="1" value="1">

In Problem 3 of Homework 10, the eigenvalues of <span class="math-inline">\\(S\\)</span> were 1 and 3. Why does subtracting <span class="math-inline">\\(\vec x\\)</span> from <span class="math-inline">\\(S\vec x\\)</span> isolate the part of <span class="math-inline">\\(\vec x\\)</span> in the eigenspace for 3? If the eigenvalues had been 2 and 3, what would you subtract instead?

</li>
<li markdown="1" value="2">

In Problem 7f, you used height in inches and height in centimeters to predict weight. With the slider at <span class="math-inline">\\(\lambda=0\\)</span>, pick any two points along the bottom of the valley. What do those points represent? Would the two models predict the same weight for a new person? Why does the valley have just one lowest point when <span class="math-inline">\\(\lambda&gt;0\\)</span>?

</li>
<li markdown="1" value="3">

In the PageRank notebook, Page 1 linked only to itself and ended up with a score near 1. A classmate says, "That means almost every page links to Page 1." How would you explain the score by tracing what happens to a visitor over many clicks? How would occasional jumps to a random page change the story?

</li>
</ol>

The video should be **just you speaking into the camera**. Your face must be visible while you are talking for the entire video. Do not include slides, a screen recording, written work, or any other visuals.

Submit your video link to the separate assignment on Pensive called **Homework 11, Problem 1 Video Link**. You can upload your video to YouTube as unlisted, share a Zoom recording link, or share a Google Drive link; whatever works. Make sure the course staff can view the video using that link.

Your submission time for Homework 11 is the latest of your two submission times: your Problem 1 video link and your PDF.

**This problem is graded on completion.** Record a video of the required length and make an honest effort to explain the question, and you will receive full credit. Your explanation does not need to be polished or perfect.

---

## Problem 2: A Matrix with a Given Eigenspace (16 pts)

Suppose <span class="math-inline">\\(S\\)</span> is a <span class="math-inline">\\(3 \times 3\\)</span> **symmetric** matrix. The eigenspace of <span class="math-inline">\\(S\\)</span> corresponding to <span class="math-inline">\\(\lambda=7\\)</span> is the plane <span class="math-inline">\\(x+2y-2z=0\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Find an orthogonal basis for this eigenspace.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Find an eigenvector of <span class="math-inline">\\(S\\)</span> corresponding to an eigenvalue other than 7. How does the Spectral Theorem in [Chapter 9.5](https://notes.eecs245.org/eigenvalues-and-eigenvectors/symmetric-matrices-spectral-theorem/) tell you where to look?

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(7 pts) Suppose <span class="math-inline">\\(\operatorname{trace}(S)=12\\)</span>. Find <span class="math-inline">\\(S\\)</span>.

</div>
</div>

</div>

---

## Problem 3: Rotations and Scaling (12 pts)

Consider the linear transformation <span class="math-inline">\\(T\colon \mathbb{R}^2 \rightarrow \mathbb{R}^2\\)</span> that performs the following three steps, in order:

<ol class="assignment-list" markdown="1" data-item-count="3" start="1" style="list-style-type: decimal;">
<li markdown="1" value="1">

Rotate clockwise by <span class="math-inline">\\(30^\circ\\)</span>.

</li>
<li markdown="1" value="2">

Multiply the <span class="math-inline">\\(x\\)</span>-coordinate by 4 and the <span class="math-inline">\\(y\\)</span>-coordinate by <span class="math-inline">\\(-2\\)</span>.

</li>
<li markdown="1" value="3">

Rotate counterclockwise by <span class="math-inline">\\(30^\circ\\)</span>.

</li>
</ol>

Let <span class="math-inline">\\(S\\)</span> be the matrix associated with <span class="math-inline">\\(T\\)</span>, so that <span class="math-inline">\\(T(\vec x)=S\vec x\\)</span> for every <span class="math-inline">\\(\vec x\in\mathbb R^2\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) From the description of <span class="math-inline">\\(T\\)</span>, find both eigenvalues of <span class="math-inline">\\(S\\)</span> and a unit eigenvector corresponding to each. <em>Hint: Which vectors does the first rotation send to the coordinate axes?</em>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(5 pts) Use your answers to part a) and the Spectral Theorem in [Chapter 9.5](https://notes.eecs245.org/eigenvalues-and-eigenvectors/symmetric-matrices-spectral-theorem/) to find <span class="math-inline">\\(S\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(3 pts) Suppose we change step 3 to a clockwise rotation by <span class="math-inline">\\(30^\circ\\)</span>. Is the matrix associated with this new transformation symmetric?

</div>
</div>

</div>

---

## Problem 4: SVD Fundamentals (20 pts)

Before getting started, make sure to refer to [Chapter 10.1](https://notes.eecs245.org/singular-value-decomposition/computing-svd/). These problems aren't as computationally intensive as they look; think about ways to be efficient.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Let <span class="math-inline">\\(A\\)</span> be a <span class="math-inline">\\(2 \times 2\\)</span> matrix with singular value decomposition <span class="math-inline">\\(A = U \Sigma V^T\\)</span> where:

<ul class="assignment-list" markdown="1" data-item-count="3">
<li markdown="1">

The first column of <span class="math-inline">\\(U\\)</span> is <span class="math-inline">\\(\vec u&#95;1 = \begin{bmatrix} 2/\sqrt{5} \\\\ 1/\sqrt{5} \end{bmatrix}\\)</span>.

</li>
<li markdown="1">

<span class="math-inline">\\(A \vec v&#95;1 = 3 \vec u&#95;1\\)</span>, where <span class="math-inline">\\(\vec v&#95;1 = \begin{bmatrix} 1/\sqrt{2} \\\\ 1/\sqrt{2} \end{bmatrix}\\)</span> is the first column of <span class="math-inline">\\(V\\)</span>.

</li>
<li markdown="1">

The second singular value of <span class="math-inline">\\(A\\)</span> is <span class="math-inline">\\(\sigma&#95;2 = 1\\)</span>.

</li>
</ul>

Give one choice of <span class="math-inline">\\(U\\)</span>, <span class="math-inline">\\(\Sigma\\)</span>, and <span class="math-inline">\\(V^T\\)</span> consistent with this information.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(8 pts) Let <span class="math-inline">\\(X = \begin{bmatrix} 1 &amp; 0 \\\\ 0 &amp; 1 \\\\ 2 &amp; -1 \\\\ 2 &amp; 2 \end{bmatrix}\\)</span>.

<ol class="assignment-list" markdown="1" data-item-count="2" start="1" style="list-style-type: decimal;">
<li markdown="1" value="1">

Compute the singular value decomposition (that is, find <span class="math-inline">\\(U\\)</span>, <span class="math-inline">\\(\Sigma\\)</span>, and <span class="math-inline">\\(V^T\\)</span>) for <span class="math-inline">\\(X\\)</span>. Do this by hand, but use `np.linalg.svd` in Python to verify your work.

</li>
<li markdown="1" value="2">

Now, compute the singular value decomposition for <span class="math-inline">\\(X^T = \begin{bmatrix} 1 &amp; 0 &amp; 2 &amp; 2 \\\\ 0 &amp; 1 &amp; -1 &amp; 2 \end{bmatrix}\\)</span>. How can you reuse your work in finding the SVD of <span class="math-inline">\\(X\\)</span> to compute the SVD of <span class="math-inline">\\(X^T\\)</span>?

</li>
</ol>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Compute the singular value decomposition for the diagonal matrix <span class="math-inline">\\(X = \begin{bmatrix} 3 &amp; 0 &amp; 0 \\\\ 0 &amp; -2 &amp; 0 \\\\ 0 &amp; 0 &amp; -2 \end{bmatrix}\\)</span>.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Compute the singular value decomposition for the rank-one matrix <span class="math-inline">\\(X = \begin{bmatrix} 0 &amp; 0 \\\\ 3 &amp; 4 \\\\ 6 &amp; 8 \end{bmatrix}\\)</span>.

<em>Hint: Can you write <span class="math-inline">\\(X\\)</span> as an outer product of two vectors? If you can, how do those vectors relate to the singular values and singular vectors of <span class="math-inline">\\(X\\)</span>?</em>

</div>
</div>

</div>

---

## Problem 5: Frobenius Norm and Low-Rank Approximation (24 pts)

As we first saw in [Chapter 3.2](https://notes.eecs245.org/vectors/norms/), the norm of a vector is a measure of its size. The "default" norm is the Euclidean, or <span class="math-inline">\\(L&#95;2\\)</span> norm, <span class="math-inline">\\(\lVert \vec v \rVert&#95;2 = \sqrt{v&#95;1^2 + v&#95;2^2 + \cdots + v&#95;n^2}\\)</span>.

Similarly, the norm of a matrix is a measure of its size. The most common matrix norm is the **Frobenius norm**, defined as

<div class="math-display">
$$
\lVert X \rVert_F = \sqrt{\sum_{i=1}^n \sum_{j=1}^d x_{ij}^2}
$$
</div>

 That is, <span class="math-inline">\\(\lVert X \rVert&#95;F\\)</span> is the square root of the sum of the squares of the elements of <span class="math-inline">\\(X\\)</span>; it treats <span class="math-inline">\\(X\\)</span> as a vector and computes its <span class="math-inline">\\(L&#95;2\\)</span> norm.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
(2 pts) Verify that <span class="math-inline">\\(\lVert X \rVert&#95;F = \sqrt{15}\\)</span> for <span class="math-inline">\\(X = \begin{bmatrix} 1 &amp; 0 \\\\ 0 &amp; 1 \\\\ 2 &amp; -1 \\\\ 2 &amp; 2 \end{bmatrix}\\)</span>.

*Notice that <span class="math-inline">\\(\sqrt{15} = \sqrt{10 + 5}\\)</span>, and in Problem 4b), you found that <span class="math-inline">\\(X\\)</span>'s singular values were <span class="math-inline">\\(\sigma&#95;1 = \sqrt{10}\\)</span> and <span class="math-inline">\\(\sigma&#95;2 = \sqrt{5}\\)</span>. We build on this idea in part **c)**.*

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Another equivalent formula for the Frobenius norm is

<div class="math-display">
$$
\lVert X \rVert_F^2 = \text{trace}(X^T X)
$$
</div>

 where <span class="math-inline">\\(\text{trace}(X^T X)\\)</span> is the sum of the diagonal entries of <span class="math-inline">\\(X^TX\\)</span>. (Notice the square on the left-hand side!) **Explain why** this is equivalent to the first definition of the Frobenius norm.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
(4 pts) Another equivalent formula for the Frobenius norm is

<div class="math-display">
$$
\lVert X \rVert_F^2 = \sum_{i=1}^r \sigma_i^2
$$
</div>

 where <span class="math-inline">\\(\sigma&#95;1, \sigma&#95;2, \ldots, \sigma&#95;r\\)</span> are the singular values of <span class="math-inline">\\(X\\)</span> and <span class="math-inline">\\(r = \text{rank}(X)\\)</span>. **Explain why** this is equivalent to the definition of the Frobenius norm from part **b)**. <em>Hint: What is the relationship between the singular values of <span class="math-inline">\\(X\\)</span> and the eigenvalues of some other matrix?</em>

The Frobenius norm allows us to make more precise the idea of a rank-<span class="math-inline">\\(k\\)</span> approximation of a matrix, first introduced in [Chapter 10.2](https://notes.eecs245.org/singular-value-decomposition/low-rank-approximation/).

Suppose <span class="math-inline">\\(X = U \Sigma V^T\\)</span> is the singular value decomposition of the <span class="math-inline">\\(n \times d\\)</span> matrix <span class="math-inline">\\(X\\)</span>, where the columns of <span class="math-inline">\\(U\\)</span> are <span class="math-inline">\\(\vec u&#95;1, \vec u&#95;2, \ldots, \vec u&#95;n \in \mathbb{R}^n\\)</span>, the singular values of <span class="math-inline">\\(X\\)</span> are <span class="math-inline">\\(\sigma&#95;1, \sigma&#95;2, \ldots, \sigma&#95;r &gt; 0\\)</span>, the columns of <span class="math-inline">\\(V\\)</span> are <span class="math-inline">\\(\vec v&#95;1, \vec v&#95;2, \ldots, \vec v&#95;d \in \mathbb{R}^d\\)</span>, and <span class="math-inline">\\(r = \text{rank}(X)\\)</span>.

The Eckart--Young--Mirsky theorem states that, for any integer <span class="math-inline">\\(k\\)</span> between 1 and <span class="math-inline">\\(r\\)</span>, the <span class="math-inline">\\(n \times d\\)</span> matrix

<div class="math-display">
$$
X_k = \sum_{i=1}^k \sigma_i \vec u_i \vec v_i^T
$$
</div>

 is the closest rank-<span class="math-inline">\\(k\\)</span> matrix to <span class="math-inline">\\(X\\)</span>, in terms of Frobenius norm. That is, if <span class="math-inline">\\(Y\\)</span> is any other <span class="math-inline">\\(n \times d\\)</span> matrix of rank <span class="math-inline">\\(k\\)</span>, then <span class="math-inline">\\(\lVert X - X&#95;k \rVert&#95;F \leq \lVert X - Y \rVert&#95;F\\)</span>. More intuitively, this says that <span class="math-inline">\\(X&#95;k\\)</span> is the matrix with the smallest mean squared error from <span class="math-inline">\\(X\\)</span>, among all <span class="math-inline">\\(n \times d\\)</span> matrices of rank <span class="math-inline">\\(k\\)</span>. We will not prove this theorem in class.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
(7 pts) Let's illustrate the above with an example. Consider the <span class="math-inline">\\(3 \times 4\\)</span> matrix <span class="math-inline">\\(X\\)</span>, whose singular value decomposition is given by

<div class="math-display">
$$
\underbrace{\begin{bmatrix} 24 & 0 & 0 & 24 \\\\ 7 & 25 & 25 & 7 \\\\ 1 & -1 & 1 & -1 \end{bmatrix}}_{X} = \underbrace{\begin{bmatrix} 0.6 & 0.8 & 0 \\\\ 0.8 & -0.6 & 0 \\\\ 0 & 0 & 1 \end{bmatrix}}_{U} \underbrace{\begin{bmatrix} 40 & 0 & 0 & 0 \\\\ 0 & 30 & 0 & 0 \\\\ 0 & 0 & 2 & 0 \end{bmatrix}}_{\Sigma} \underbrace{\begin{bmatrix} 1/2 & 1/2 & 1/2 & 1/2 \\\\ 1/2 & -1/2 & -1/2 & 1/2 \\\\ 1/2 & -1/2 & 1/2 & -1/2 \\\\ -1/2 & -1/2 & 1/2 & 1/2 \end{bmatrix}}_{V^T}
$$
</div>

For <span class="math-inline">\\(k = 1, 2, 3\\)</span>, compute the rank-<span class="math-inline">\\(k\\)</span> approximation <span class="math-inline">\\(X&#95;k = \sum&#95;{i=1}^k \sigma&#95;i \vec u&#95;i \vec v&#95;i^T\\)</span> and the Frobenius norm of the approximation error, <span class="math-inline">\\(\lVert X - X&#95;k \rVert&#95;F\\)</span>.

Feel free to do the computations by hand or using `numpy`. If you use `numpy`, make sure to include screenshots of any code you write and its outputs, and **don't** use `np.linalg.svd`; instead, enter the SVD we provided you with and use `np.outer` to compute the outer product of two vectors.

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">e)</div>
<div class="assignment-part-content" markdown="1">
(7 pts) Open the **supplemental Jupyter Notebook** we've created for Homework 11, which can either be found [here](https://github.com/eecs245/fa26-code/blob/main/homeworks/hw11/hw11.ipynb) in the course GitHub repository, or [here](https://datahub.eecs245.org/hub/user-redirect/git-pull?repo=https%3A%2F%2Fgithub.com%2Feecs245%2Ffa26-code&urlpath=tree%2Ffa26-code%2Fhomeworks%2Fhw11%2Fhw11.ipynb&branch=main) on DataHub.

There, you're asked to implement the rank-<span class="math-inline">\\(k\\)</span> approximation of an image of your choosing, similar to the [Image Compression example in Chapter 10.2](https://notes.eecs245.org/singular-value-decomposition/low-rank-approximation/#example-image-compression).

More instructions are provided in the notebook. This problem is **not autograded**. Rather, in your submission to this part, include screenshots of all of your code and outputs here.

</div>
</div>

</div>

---

## Problem 6: Principal Components Analysis (18 pts)

**Make sure you've completed Problem 5 before attempting this problem.**

This problem involves a practical exploration of principal components analysis (PCA), perhaps the most interesting application of the singular value decomposition.

There are two ways to access the supplemental Jupyter Notebook:

<ul class="assignment-list" markdown="1" data-item-count="2">
<li markdown="1">

**Option 1**: Set up a Jupyter Notebook environment locally, use `git` to clone our [course repository](https://github.com/eecs245/fa26-code/tree/main), and open `homeworks/hw11/hw11.ipynb`. For instructions on how to do this, see the [Tech Support](https://eecs245.org/env-setup/#option-1-local-setup) page of the course website.

</li>
<li markdown="1">

**Option 2**: Click [here](https://datahub.eecs245.org/hub/user-redirect/git-pull?repo=https%3A%2F%2Fgithub.com%2Feecs245%2Ffa26-code&urlpath=tree%2Ffa26-code%2Fhomeworks%2Fhw11%2Fhw11.ipynb&branch=main) to open `hw11.ipynb` on DataHub. Before doing so, read the instructions on the [Tech Support](https://eecs245.org/env-setup/#option-2-using-the-eecs-245-datahub) page on how to use the DataHub.

</li>
</ul>

**This problem is NOT autograded**. Instead, complete the five tasks mentioned in Problem 6 of the notebook, and include screenshots of all of your code and outputs here, along with your written answers to Tasks 3 and 5.

{% endraw %}
