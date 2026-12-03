---
layout: page
title: "Lab 11: Diagonalization, Spectral Theorem, SVD"
description: "Lab 11: Diagonalization, Spectral Theorem, SVD activities."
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

# Lab 11: Diagonalization, Spectral Theorem, SVD

**due** by the end of your lab section on Wednesday, December 2nd, 2026

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab11/lab11.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab11/lab11-solutions.pdf" target="_blank">Solutions PDF ✅</a>
</div>

{: .yellow }
<div markdown="1">
Each lab worksheet will contain several activities, some of which will involve writing code and others that will involve writing math on paper. To receive credit for a lab, you must complete all activities and show your lab TA by the end of the lab section.

While you must get checked off by your lab TA **individually**, we encourage you to form groups with 1-2 other students to complete the activities together.
</div>

---

## Activities

- [Activity 1: Fundamentals](#activity-1-fundamentals)
- [Activity 2: Symmetric Matrices](#activity-2-symmetric-matrices)
- [Activity 3: Quadratic Forms Return](#activity-3-quadratic-forms-return)
- [Activity 4: SVD Fundamentals](#activity-4-svd-fundamentals)

---

## Activity 1: Fundamentals

Let <span class="math-inline">\\(A = \begin{bmatrix} 3 &amp; 2 &amp; 0 \\\\ 2 &amp; 3 &amp; 0 \\\\ 0 &amp; 0 &amp; 5 \end{bmatrix}\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
Find the eigenvalues of <span class="math-inline">\\(A\\)</span> and their algebraic multiplicities. <em>Hint: Be efficient; use the fact that <span class="math-inline">\\(A\\)</span> is block diagonal.</em>

<details markdown="1"><summary>Solution</summary>

The eigenvalues of a block diagonal matrix come from combining the eigenvalues of its blocks, counting multiplicities. Here the blocks are

<div class="math-display">
$$
A_1 = \begin{bmatrix}3 & 2 \\\\ 2 & 3\end{bmatrix},
\qquad A_2 = \begin{bmatrix}5\end{bmatrix}
$$
</div>

 For <span class="math-inline">\\(A&#95;1\\)</span>, adding its columns gives <span class="math-inline">\\(\begin{bmatrix}5 \\\\ 5\end{bmatrix}\\)</span>, and subtracting its second column from its first gives <span class="math-inline">\\(\begin{bmatrix}1 \\\\ -1\end{bmatrix}\\)</span>. In other words,

<div class="math-display">
$$
A_1\begin{bmatrix}1 \\\\ 1\end{bmatrix} = 5\begin{bmatrix}1 \\\\ 1\end{bmatrix},
\qquad
A_1\begin{bmatrix}1 \\\\ -1\end{bmatrix} = 1\begin{bmatrix}1 \\\\ -1\end{bmatrix}
$$
</div>

 So <span class="math-inline">\\(A&#95;1\\)</span> contributes one <span class="math-inline">\\(5\\)</span> and one <span class="math-inline">\\(1\\)</span>. The <span class="math-inline">\\(1\times1\\)</span> block <span class="math-inline">\\(A&#95;2\\)</span> contributes another <span class="math-inline">\\(5\\)</span>. Combining the two blocks gives <span class="math-inline">\\(\boxed{\mathrm{AM}(1)=1}\\)</span> and <span class="math-inline">\\(\boxed{\mathrm{AM}(5)=2}\\)</span>.
</details>



</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Recall that <span class="math-inline">\\(A=\left[\begin{smallmatrix}3&amp;2&amp;0\\\\2&amp;3&amp;0\\\\0&amp;0&amp;5\end{smallmatrix}\right]\\)</span>.

Find a basis for the eigenspace corresponding to each eigenvalue.

<details markdown="1"><summary>Solution</summary>

Extend each eigenvector of <span class="math-inline">\\(A&#95;1\\)</span> from part (a) by putting a zero in the third coordinate. The block <span class="math-inline">\\(A&#95;2\\)</span> contributes one more eigenvector for <span class="math-inline">\\(\lambda=5\\)</span>, the vector along the third coordinate axis. This gives the following bases:

<div class="math-display">
$$
\lambda=1:\quad
\left\{\begin{bmatrix}1\\\\-1\\\\0\end{bmatrix}\right\},
\qquad
\lambda=5:\quad
\left\{\begin{bmatrix}1\\\\1\\\\0\end{bmatrix},
       \begin{bmatrix}0\\\\0\\\\1\end{bmatrix}\right\}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
This particular <span class="math-inline">\\(A\\)</span> is diagonalizable. Diagonalize <span class="math-inline">\\(A\\)</span> by finding a matrix <span class="math-inline">\\(V\\)</span> and a diagonal matrix <span class="math-inline">\\(\Lambda\\)</span> such that <span class="math-inline">\\(A = V \Lambda V^{-1}\\)</span>.

<details markdown="1"><summary>Solution</summary>

Using the eigenvectors from part (b) as the columns of <span class="math-inline">\\(V\\)</span>, and putting their eigenvalues in the same order on the diagonal of <span class="math-inline">\\(\Lambda\\)</span>, gives

<div class="math-display">
$$
V=\begin{bmatrix}1&1&0\\\\-1&1&0\\\\0&0&1\end{bmatrix},
\qquad
\Lambda=\begin{bmatrix}1&0&0\\\\0&5&0\\\\0&0&5\end{bmatrix}.
$$
</div>

 Then <span class="math-inline">\\(AV=V\Lambda\\)</span>, so <span class="math-inline">\\(A=V\Lambda V^{-1}\\)</span>.

Since <span class="math-inline">\\(A\\)</span> is symmetric, the **spectral theorem** tells us we can also write <span class="math-inline">\\(A=Q\Lambda Q^T\\)</span>, where the columns of <span class="math-inline">\\(Q\\)</span> are orthonormal eigenvectors of <span class="math-inline">\\(A\\)</span>. Eigenvectors for distinct eigenvalues are automatically orthogonal. Within the eigenspace for the repeated eigenvalue <span class="math-inline">\\(5\\)</span>, we need to choose two orthogonal vectors. Our choices <span class="math-inline">\\(\begin{bmatrix}1\\\\1\\\\0\end{bmatrix}\\)</span> and <span class="math-inline">\\(\begin{bmatrix}0\\\\0\\\\1\end{bmatrix}\\)</span> already have dot product zero.

All three columns of <span class="math-inline">\\(V\\)</span> are therefore orthogonal, but the first two have length <span class="math-inline">\\(\sqrt{2}\\)</span>, so <span class="math-inline">\\(V^T\ne V^{-1}\\)</span>. Dividing each of those two columns by <span class="math-inline">\\(\sqrt{2}\\)</span> gives

<div class="math-display">
$$
Q=\begin{bmatrix}1/\sqrt{2}&1/\sqrt{2}&0\\\\-1/\sqrt{2}&1/\sqrt{2}&0\\\\0&0&1\end{bmatrix}.
$$
</div>

 Scaling an eigenvector preserves its eigenvalue, so we use the same <span class="math-inline">\\(\Lambda\\)</span>. Now <span class="math-inline">\\(Q^{-1}=Q^T\\)</span>, and multiplying gives

<div class="math-display">
$$
Q\Lambda Q^T
=\begin{bmatrix}1/\sqrt{2}&5/\sqrt{2}&0\\\\-1/\sqrt{2}&5/\sqrt{2}&0\\\\0&0&5\end{bmatrix}
\begin{bmatrix}1/\sqrt{2}&-1/\sqrt{2}&0\\\\1/\sqrt{2}&1/\sqrt{2}&0\\\\0&0&1\end{bmatrix}
=\begin{bmatrix}3&2&0\\\\2&3&0\\\\0&0&5\end{bmatrix}=A.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
*Adapted from Fall 2025 Final Exam, Problem 9(c).* Suppose <span class="math-inline">\\(B=\begin{bmatrix}2&amp;1\\\\c&amp;6\end{bmatrix}\\)</span> has real eigenvalues and is **not diagonalizable**. Find <span class="math-inline">\\(c\\)</span> and both eigenvalues of <span class="math-inline">\\(B\\)</span>. Justify your answer.

<details markdown="1"><summary>Solution</summary>

Two distinct eigenvalues would give two linearly independent eigenvectors, so the eigenvalues must be equal. Their sum is <span class="math-inline">\\(\operatorname{trace}(B)=8\\)</span>, so both are <span class="math-inline">\\(\boxed{4}\\)</span>. Their product is <span class="math-inline">\\(\det(B)=12-c\\)</span>, so <span class="math-inline">\\(16=12-c\\)</span> gives <span class="math-inline">\\(\boxed{c=-4}\\)</span>.

For this value, <span class="math-inline">\\(B-4I=\begin{bmatrix}-2&amp;1\\\\-4&amp;2\end{bmatrix}\\)</span> has rank 1. Its null space has dimension 1, so the repeated eigenvalue has only one linearly independent eigenvector.
</details>

</div>
</div>

</div>

---

## Activity 2: Symmetric Matrices

Suppose <span class="math-inline">\\(A\\)</span> is a symmetric <span class="math-inline">\\(n \times n\\)</span> matrix, meaning <span class="math-inline">\\(A = A^T\\)</span>. Symmetric matrices have a special property, described by the spectral theorem: **the eigenvectors corresponding to different eigenvalues are orthogonal**. Below, we provide a proof of this fact.

`1.` Let <span class="math-inline">\\(\vec v&#95;i\\)</span> be an eigenvector of <span class="math-inline">\\(A\\)</span> with eigenvalue <span class="math-inline">\\(\lambda&#95;i\\)</span>, so <span class="math-inline">\\(A \vec v&#95;i = \lambda&#95;i \vec v&#95;i\\)</span>.

`2.` Let <span class="math-inline">\\(\vec v&#95;j\\)</span> be an eigenvector of <span class="math-inline">\\(A\\)</span> with eigenvalue <span class="math-inline">\\(\lambda&#95;j\\)</span>, where <span class="math-inline">\\(\lambda&#95;i \neq \lambda&#95;j\\)</span>, so <span class="math-inline">\\(A \vec v&#95;j = \lambda&#95;j \vec v&#95;j\\)</span>.

`3.` The dot product of <span class="math-inline">\\(\vec v&#95;i\\)</span> and <span class="math-inline">\\(A \vec v&#95;j\\)</span> is <span class="math-inline">\\(\vec v&#95;i \cdot (A \vec v&#95;j) = \vec v&#95;i \cdot (\lambda&#95;j \vec v&#95;j) = \lambda&#95;j (\vec v&#95;i \cdot \vec v&#95;j)\\)</span>.

`4.` But also, <span class="math-inline">\\(\vec v&#95;i \cdot (A \vec v&#95;j) = \vec v&#95;i^T A \vec v&#95;j = \vec v&#95;i^T A^T \vec v&#95;j = (A \vec v&#95;i)^T \vec v&#95;j = \lambda&#95;i \vec v&#95;i^T \vec v&#95;j = \lambda&#95;i (\vec v&#95;i \cdot \vec v&#95;j)\\)</span>.

`5.` The final expressions in both cases are equal, so <span class="math-inline">\\(\lambda&#95;j (\vec v&#95;i \cdot \vec v&#95;j) = \lambda&#95;i (\vec v&#95;i \cdot \vec v&#95;j)\\)</span>.

`6.` Equivalently, <span class="math-inline">\\((\lambda&#95;j - \lambda&#95;i) (\vec v&#95;i \cdot \vec v&#95;j) = 0\\)</span>. But since <span class="math-inline">\\(\lambda&#95;i \neq \lambda&#95;j\\)</span>, we must have <span class="math-inline">\\(\vec v&#95;i \cdot \vec v&#95;j = 0\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
In which line did we use the fact that <span class="math-inline">\\(A\\)</span> is symmetric? Select the line below, and then in that line, circle the specific part of the equation that uses the fact that <span class="math-inline">\\(A = A^T\\)</span>.

<div class="mc-options"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 1</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 2</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 3</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 4</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 5</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 6</span></div>

<details markdown="1"><summary>Solution</summary>

<div class="mc-options"><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 1</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 2</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 3</span><span class="mc-option"><span class="mc-bubble mc-correct" aria-hidden="true"></span> 4</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 5</span><span class="mc-option"><span class="mc-bubble" aria-hidden="true"></span> 6</span></div>

Line 4 is the only line that uses the fact that <span class="math-inline">\\(A = A^T\\)</span>, but it's the most important line in the proof. Specifically, here's where we used that fact:

<div class="math-display">
$$
\vec v_i^T A \vec v_j = \vec v_i^T A^T \vec v_j
$$
</div>

By using <span class="math-inline">\\(A = A^T\\)</span> here, we were able to write <span class="math-inline">\\(\vec v&#95;i \cdot (A \vec v&#95;j)\\)</span> as <span class="math-inline">\\(\vec v&#95;i^T A^T \vec v&#95;j = (A \vec v&#95;i) \cdot \vec v&#95;j\\)</span>, which was key to our final expression.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
The **spectral theorem** states that any symmetric <span class="math-inline">\\(n \times n\\)</span> matrix <span class="math-inline">\\(A\\)</span> can be diagonalized by an orthogonal matrix <span class="math-inline">\\(Q\\)</span> through

<div class="math-display">
$$
A = Q \Lambda Q^T
$$
</div>

Explain how this relates to the "regular" diagonalization <span class="math-inline">\\(A = V \Lambda V^{-1}\\)</span>. Why does the equation above contain <span class="math-inline">\\(Q^T\\)</span> instead of <span class="math-inline">\\(Q^{-1}\\)</span>?

<details markdown="1"><summary>Solution</summary>

A standard (not necessarily symmetric) matrix <span class="math-inline">\\(A\\)</span> that is diagonalizable can be written as

<div class="math-display">
$$
A = V \Lambda V^{-1}
$$
</div>

If <span class="math-inline">\\(A\\)</span> is symmetric and can be written <span class="math-inline">\\(A = Q \Lambda Q^T\\)</span>, then the fact that we have <span class="math-inline">\\(Q^T\\)</span> instead of <span class="math-inline">\\(Q^{-1}\\)</span> stems from the fact that orthogonal matrices satisfy <span class="math-inline">\\(Q^T = Q^{-1}\\)</span>. This comes from the fact that <span class="math-inline">\\(Q^TQ = QQ^T = I\\)</span>. Transposes are easier to compute than inverses, and easier to interpret, too: if <span class="math-inline">\\(Q\\)</span> is a rotation, then <span class="math-inline">\\(Q^T\\)</span> is the inverse rotation, i.e. a rotation by the opposite amount.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
Symmetric matrices play a big role in solving optimization problems in machine learning. You'll get a taste of this in [Homework 10, Problem 7](https://eecs245.org/resources/homeworks/hw10/#problem-7-regularization-22-pts), which discusses *ridge regression* and *regularization*, ideas that we use to make sure that our models are not overfitting to training data.

Here, we'll prove a related fact: **if <span class="math-inline">\\(A\\)</span> is an <span class="math-inline">\\(n \times n\\)</span> symmetric matrix and all of its eigenvalues are non-negative, then <span class="math-inline">\\(A\\)</span> is positive semidefinite.** A symmetric matrix <span class="math-inline">\\(A\\)</span> is positive semidefinite if and only if <span class="math-inline">\\(\boxed{\vec v^T A \vec v \geq 0}\\)</span> for all <span class="math-inline">\\(\vec v \in \mathbb{R}^n\\)</span>. One interpretation: this means the quadratic form <span class="math-inline">\\(f(\vec v) = \vec v^T A \vec v\\)</span> is always greater than or equal to 0, no matter what <span class="math-inline">\\(\vec v\\)</span> is.

Let's work through the proof step-by-step: we will do some of it for you, and you'll complete the rest. (To be precise, we're only proving one direction of the "if and only if" statement; [Homework 10, Problem 7c](https://eecs245.org/resources/homeworks/hw10/#problem-7-regularization-22-pts), proves the related fact that <span class="math-inline">\\(X^TX\\)</span> has non-negative eigenvalues!) First, since <span class="math-inline">\\(A\\)</span> is symmetric, the **spectral theorem** tells us that <span class="math-inline">\\(A\\)</span> can be written as

<div class="math-display">
$$
A = Q \Lambda Q^T
$$
</div>

 where <span class="math-inline">\\(Q\\)</span> is an orthogonal matrix and <span class="math-inline">\\(\Lambda\\)</span> is a diagonal matrix with the eigenvalues of <span class="math-inline">\\(A\\)</span> on the diagonal. This is the eigenvector decomposition of <span class="math-inline">\\(A\\)</span>.

On top of that, suppose that all of <span class="math-inline">\\(A\\)</span>'s eigenvalues, <span class="math-inline">\\(\lambda&#95;1, \lambda&#95;2, \ldots, \lambda&#95;n\\)</span>, are non-negative.

Now, let <span class="math-inline">\\(\vec v\\)</span> be some arbitrary vector (not necessarily an eigenvector of <span class="math-inline">\\(A\\)</span>) in <span class="math-inline">\\(\mathbb{R}^n\\)</span>. Then, eventually we need to show that <span class="math-inline">\\(\vec v^T A \vec v \geq 0\\)</span>, regardless of what <span class="math-inline">\\(\vec v\\)</span> is. Let's start by expanding <span class="math-inline">\\(\vec v^T A \vec v\\)</span> using the fact that <span class="math-inline">\\(A = Q \Lambda Q^T\\)</span>.

<div class="math-display">
$$
\vec v^T A \vec v = \vec v^T (Q \Lambda Q^T) \vec v = (\vec v^T Q) \Lambda (Q^T \vec v)
$$
</div>

Suppose that <span class="math-inline">\\(\vec y = Q^T \vec v\\)</span>. Then, <span class="math-inline">\\(\vec y^T = (Q^T \vec v)^T = \vec v^T Q\\)</span>. This seems like an arbitrary maneuver, but it will be useful in a moment.

<div class="math-display">
$$
\begin{align*}
\vec v^T A \vec v &= \vec y^T \Lambda \vec y =\begin{bmatrix} y_1 & y_2 & \ldots & y_n \end{bmatrix}
\begin{bmatrix}
\lambda_1 & 0 & \ldots & 0 \\\\
0 & \lambda_2 & \ldots & 0 \\\\
\vdots & \vdots & \ddots & \vdots \\\\
0 & 0 & \ldots & \lambda_n
\end{bmatrix}
\begin{bmatrix}
y_1 \\\\ y_2 \\\\ \vdots \\\\ y_n
\end{bmatrix}
\end{align*}
$$
</div>

**Your job** is to complete the rest of the proof. Show that if <span class="math-inline">\\(A\\)</span> is an <span class="math-inline">\\(n \times n\\)</span> symmetric matrix and all of its eigenvalues are non-negative, then <span class="math-inline">\\(\vec v^T A \vec v \geq 0\\)</span> for all <span class="math-inline">\\(\vec v \in \mathbb{R}^n\\)</span>.

<details markdown="1"><summary>Solution</summary>

<div class="math-display">
$$
\begin{align*}
\vec v^T A \vec v &= \vec y^T \Lambda \vec y \\\\
&= \begin{bmatrix} y_1 & y_2 & \ldots & y_n \end{bmatrix}
\begin{bmatrix}
\lambda_1 & 0 & \ldots & 0 \\\\
0 & \lambda_2 & \ldots & 0 \\\\
\vdots & \vdots & \ddots & \vdots \\\\
0 & 0 & \ldots & \lambda_n
\end{bmatrix}
\begin{bmatrix}
y_1 \\\\ y_2 \\\\ \vdots \\\\ y_n
\end{bmatrix} \\\\
&= \begin{bmatrix}
y_1 & y_2 & \ldots & y_n
\end{bmatrix}  \begin{bmatrix} \lambda_1 y_1 \\\\ \lambda_2 y_2 \\\\ \vdots \\\\ \lambda_n y_n \end{bmatrix} \\\\
&= \sum_{i=1}^n \lambda_i y_i^2
\end{align*}
$$
</div>

Remember that none of the <span class="math-inline">\\(\lambda&#95;i\\)</span>'s are negative. So, each term <span class="math-inline">\\(\lambda&#95;i y&#95;i^2\\)</span> is non-negative too, meaning the entire sum <span class="math-inline">\\(\sum&#95;{i=1}^n \lambda&#95;i y&#95;i^2\\)</span> is non-negative. What we've shown is that if <span class="math-inline">\\(\vec v\\)</span> is **any** vector in <span class="math-inline">\\(\mathbb{R}^n\\)</span>, then <span class="math-inline">\\(\vec v^T A \vec v\\)</span> ends up being a sum of this form, which is always non-negative, so <span class="math-inline">\\(\vec v^T A \vec v \geq 0\\)</span>, and thus <span class="math-inline">\\(A\\)</span> is positive semidefinite.
</details>

</div>
</div>

</div>

---

## Activity 3: Quadratic Forms Return

Open Desmos in 3D mode at [desmos.com/3d](https://www.desmos.com/3d) and write <span class="math-inline">\\(z = x^{2}+2bxy+16y^{2}\\)</span>. This should show you a 3D surface along with a slider for <span class="math-inline">\\(b\\)</span>. Drag the slider to see how the shape of the surface changes for different <span class="math-inline">\\(b\\)</span>'s. You should notice that depending on the value of <span class="math-inline">\\(b\\)</span>, the surface may or may not have a global minimum. Let's explore!

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
<span class="math-inline">\\(z\\)</span> is a quadratic form, <span class="math-inline">\\(f(\vec x) = \vec x^T A \vec x\\)</span>, where <span class="math-inline">\\(\vec x = \begin{bmatrix} x \\\\ y \end{bmatrix}\\)</span> and <span class="math-inline">\\(A\\)</span> is a symmetric matrix. Find <span class="math-inline">\\(A\\)</span>.

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(A = \begin{bmatrix} 1 &amp; b \\\\ b &amp; 16 \end{bmatrix}\\)</span>.

To see where this comes from, let's expand <span class="math-inline">\\(f(\vec x) = \vec x^T A \vec x\\)</span>:

<div class="math-display">
$$
\begin{align*}
f(\vec x) &= \vec x^T A \vec x \\\\
&= \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} 1 & b \\\\ b & 16 \end{bmatrix} \begin{bmatrix} x \\\\ y \end{bmatrix} \\\\
&= \begin{bmatrix} x & y \end{bmatrix} \begin{bmatrix} x + by \\\\ bx + 16y \end{bmatrix} \\\\
&= x(x + by) + y(bx + 16y) \\\\
&= x^2 + bxy + bxy + 16y^2 \\\\
&= x^2 + 2bxy + 16y^2
\end{align*}
$$
</div>

So, <span class="math-inline">\\(A = \begin{bmatrix} 1 &amp; b \\\\ b &amp; 16 \end{bmatrix}\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
For a vector-to-scalar function <span class="math-inline">\\(f: \mathbb{R}^n \to \mathbb{R}\\)</span>, the **Hessian** of <span class="math-inline">\\(f\\)</span>, denoted <span class="math-inline">\\(\nabla^2 f\\)</span>, is the <span class="math-inline">\\(n \times n\\)</span> matrix of second partial derivatives of <span class="math-inline">\\(f\\)</span>. Find <span class="math-inline">\\(\nabla^2 f\\)</span> for <span class="math-inline">\\(f(\vec x) = \vec x^T A \vec x\\)</span>.

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(\nabla^2 f = \begin{bmatrix} 2 &amp; 2b \\\\ 2b &amp; 32 \end{bmatrix}\\)</span>.

To find the second partial derivatives of <span class="math-inline">\\(f\\)</span>, we first find the first partial derivatives:

<div class="math-display">
$$
\begin{align*}
f(\vec x) = \vec x^T A \vec x &= x^2 + 2bxy + 16y^2 \\\\
\frac{\partial f}{\partial x} &= 2x + 2by \\\\
\frac{\partial f}{\partial y} &= 2bx + 32y
\end{align*}
$$
</div>

Since there are two first partial derivatives, there are <span class="math-inline">\\(2 \times 2 = 4\\)</span> second partial derivatives. We can find them all by taking the partial derivatives of the first partial derivatives:

<div class="math-display">
$$
\begin{align*}
\frac{\partial^2 f}{\partial x^2} &= \frac{\partial}{\partial x} \left( 2x + 2by \right) = 2 \\\\
\frac{\partial^2 f}{\partial x \partial y} &= \frac{\partial}{\partial y} \left( 2x + 2by \right) = 2b \\\\
\frac{\partial^2 f}{\partial y \partial x} &= \frac{\partial}{\partial x} \left( 2bx + 32y \right) = 2b \\\\
\frac{\partial^2 f}{\partial y^2} &= \frac{\partial}{\partial y} \left( 2bx + 32y \right) = 32
\end{align*}
$$
</div>

Note that <span class="math-inline">\\(\frac{\partial^2 f}{\partial x \partial y} = \frac{\partial^2 f}{\partial y \partial x}\\)</span>, which is a general property of second partial derivatives --- it doesn't matter which order we take the derivatives in. So, the Hessian is

<div class="math-display">
$$
\nabla^2 f = \begin{bmatrix} 2 & 2b \\\\ 2b & 32 \end{bmatrix}
$$
</div>

Notice that this is just <span class="math-inline">\\(2A\\)</span>!
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
A symmetric matrix <span class="math-inline">\\(A\\)</span> is **positive semidefinite** (PSD) if <span class="math-inline">\\(\vec v^T A \vec v \geq 0\\)</span> for all <span class="math-inline">\\(\vec v \in \mathbb{R}^n\\)</span>. In English, this says that <span class="math-inline">\\(A\\)</span> is positive semidefinite if the quadratic form <span class="math-inline">\\(f(\vec v) = \vec v^T A \vec v\\)</span> is always non-negative for all <span class="math-inline">\\(\vec v \in \mathbb{R}^n\\)</span>. Two relevant facts:

<ul class="assignment-list" markdown="1" data-item-count="2">
<li markdown="1">

A twice continuously differentiable vector-to-scalar function <span class="math-inline">\\(f\\)</span> is **convex** if its Hessian is PSD.

</li>
<li markdown="1">

A symmetric matrix <span class="math-inline">\\(A\\)</span> is PSD if and only if all of its eigenvalues are non-negative.

</li>
</ul>

Using the facts above, find the range of values <span class="math-inline">\\(b\\)</span> for which <span class="math-inline">\\(f\\)</span> is convex, and verify your answer by dragging the slider on Desmos.

<details markdown="1"><summary>Solution</summary>

As long as <span class="math-inline">\\(-4 \leq b \leq 4\\)</span>, the Hessian is PSD, and <span class="math-inline">\\(f\\)</span> is convex.

Recall from the previous part that the Hessian is

<div class="math-display">
$$
\nabla^2 f = \begin{bmatrix} 2 & 2b \\\\ 2b & 32 \end{bmatrix} = 2A
$$
</div>

<span class="math-inline">\\(f\\)</span> is convex if and only if <span class="math-inline">\\(2A\\)</span> is PSD, which means that both of <span class="math-inline">\\(2A\\)</span>'s eigenvalues are non-negative. Let <span class="math-inline">\\(\lambda&#95;1\\)</span> and <span class="math-inline">\\(\lambda&#95;2\\)</span> be <span class="math-inline">\\(2A\\)</span>'s eigenvalues. Then, we need <span class="math-inline">\\(\lambda&#95;1 \geq 0\\)</span> and <span class="math-inline">\\(\lambda&#95;2 \geq 0\\)</span>. How do we ensure this?

Let's recall the facts about the trace and determinant:

<ul class="assignment-list" markdown="1" data-item-count="2">
<li markdown="1">

The sum of <span class="math-inline">\\(2A\\)</span>'s eigenvalues, <span class="math-inline">\\(\lambda&#95;1 + \lambda&#95;2\\)</span>, is equal to the trace of <span class="math-inline">\\(2A\\)</span>, <span class="math-inline">\\(\text{trace}(2A)\\)</span>, which is the sum of the diagonal entries of <span class="math-inline">\\(2A\\)</span>. Here, this is <span class="math-inline">\\(2 + 32 = 34\\)</span>.

</li>
<li markdown="1">

The product of <span class="math-inline">\\(2A\\)</span>'s eigenvalues, <span class="math-inline">\\(\lambda&#95;1 \lambda&#95;2\\)</span>, is equal to the determinant of <span class="math-inline">\\(2A\\)</span>, <span class="math-inline">\\(\det(2A)\\)</span>, which is <span class="math-inline">\\(2 \cdot 32 - (2b)^2 = 64 - 4b^2\\)</span>.

</li>
</ul>

The fact that <span class="math-inline">\\(\lambda&#95;1 + \lambda&#95;2 = 34\\)</span> means that no matter what <span class="math-inline">\\(b\\)</span> is, at least one of the eigenvalues is non-negative, since you can't add two negative numbers and get a positive sum.

So, let's focus our attention on the product of the eigenvalues, <span class="math-inline">\\(\lambda&#95;1 \lambda&#95;2 = 64 - 4b^2\\)</span>. We need this to be <span class="math-inline">\\(\geq 0\\)</span>, because if it were negative, then one of the eigenvalues would be negative (since multiplying a positive number by a negative number gives a negative number).

Using this reasoning, we need <span class="math-inline">\\(64 - 4b^2 \geq 0\\)</span>, which simplifies to <span class="math-inline">\\(4b^2 \leq 64\\)</span>, which simplifies to <span class="math-inline">\\(b^2 \leq 16\\)</span>, which simplifies to <span class="math-inline">\\(-4 \leq b \leq 4\\)</span>. If <span class="math-inline">\\(|b| &gt; 4\\)</span>, then one of the eigenvalues would be negative, <span class="math-inline">\\(2A\\)</span> would not be PSD, and <span class="math-inline">\\(f\\)</span> would not be convex.

Notice that in this case, the "test" for convexity ended up simplifying to checking whether the determinant of <span class="math-inline">\\(A\\)</span> is non-negative. That is true, in general, for quadratic forms <span class="math-inline">\\(f(\vec x) = \vec x^T A \vec x\\)</span> where <span class="math-inline">\\(A\\)</span> is a <span class="math-inline">\\(2 \times 2\\)</span>symmetric matrix. But if <span class="math-inline">\\(A\\)</span> is <span class="math-inline">\\(3 \times 3\\)</span> or larger, the determinant test alone isn't sufficient; it's possible to have a positive determinant and trace but a negative eigenvalue in a <span class="math-inline">\\(3 \times 3\\)</span> matrix. What **is** true in general is that if <span class="math-inline">\\(A\\)</span> is a symmetric <span class="math-inline">\\(n \times n\\)</span> matrix, then <span class="math-inline">\\(f(\vec x) = \vec x^T A \vec x\\)</span> is convex if and only if all of <span class="math-inline">\\(A\\)</span>'s eigenvalues are non-negative.
</details>

</div>
</div>

</div>

---

### Introduction: Singular Value Decomposition

([Chapters 10.1](https://notes.eecs245.org/singular-value-decomposition/computing-svd/) and [10.2](https://notes.eecs245.org/singular-value-decomposition/low-rank-approximation/))

Suppose <span class="math-inline">\\(X\\)</span> is any <span class="math-inline">\\(n \times d\\)</span> matrix. Then, there exists a **singular value decomposition (SVD)** of <span class="math-inline">\\(X\\)</span> of the form

<div class="math-display">
$$
X = U \Sigma V^T
$$
</div>

 where:

<table>
<thead>
<tr>
<th style="text-align: left;"><strong>Matrix</strong></th>
<th style="text-align: center;"><strong>Shape</strong></th>
<th style="text-align: left;"><strong>Values Come From</strong></th>
<th style="text-align: left;"><strong>Properties</strong></th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><span class="math-inline">\(U\)</span></td>
<td style="text-align: center;"><span class="math-inline">\(n \times n\)</span></td>
<td style="text-align: left;">Columns are eigenvectors of <span class="math-inline">\(XX^T\)</span>, called the <strong>left singular vectors</strong> of <span class="math-inline">\(X\)</span></td>
<td style="text-align: left;">Orthogonal, <span class="math-inline">\(U^TU = UU^T = I&#95;{n \times n}\)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="math-inline">\(\Sigma\)</span></td>
<td style="text-align: center;"><span class="math-inline">\(n \times d\)</span></td>
<td style="text-align: left;">Each <strong>singular value</strong> <span class="math-inline">\(\sigma&#95;i\)</span> is the square root of the <span class="math-inline">\(i\)</span>-th largest eigenvalue of <span class="math-inline">\(X^TX\)</span> (or <span class="math-inline">\(XX^T\)</span>)</td>
<td style="text-align: left;">Diagonal, with value in position <span class="math-inline">\((i, i)\)</span> equal to <span class="math-inline">\(\sigma&#95;i\)</span> for <span class="math-inline">\(i=1,2,\dots,r = \text{rank}(X)\)</span></td>
</tr>
<tr>
<td style="text-align: left;"><span class="math-inline">\(V\)</span></td>
<td style="text-align: center;"><span class="math-inline">\(d \times d\)</span></td>
<td style="text-align: left;">Columns are eigenvectors of <span class="math-inline">\(X^TX\)</span>, called the <strong>right singular vectors</strong> of <span class="math-inline">\(X\)</span></td>
<td style="text-align: left;">Orthogonal, <span class="math-inline">\(V^TV = VV^T = I&#95;{d \times d}\)</span></td>
</tr>
</tbody>
</table>

If <span class="math-inline">\\(\vec u&#95;i\\)</span> and <span class="math-inline">\\(\vec v&#95;i\\)</span> are the <span class="math-inline">\\(i\\)</span>-th left and right singular vectors of <span class="math-inline">\\(X\\)</span>, respectively, then

<div class="math-display">
$$
\boxed{X\vec v_i = \sigma_i\vec u_i}
$$
</div>

 In matrix form, this is <span class="math-inline">\\(XV = U\Sigma\\)</span>, or equivalently, <span class="math-inline">\\(X = U\Sigma V^T\\)</span>.

Where do the definitions in the table come from? If <span class="math-inline">\\(X\\)</span> is <span class="math-inline">\\(n \times d\\)</span>, then <span class="math-inline">\\(X^TX\\)</span> is <span class="math-inline">\\(d \times d\\)</span> and <span class="math-inline">\\(XX^T\\)</span> is <span class="math-inline">\\(n \times n\\)</span>. Both are square and symmetric. Substituting <span class="math-inline">\\(X=U\Sigma V^T\\)</span> and using <span class="math-inline">\\(U^TU=I\\)</span> and <span class="math-inline">\\(V^TV=I\\)</span> gives

<div class="math-display">
$$
\begin{align*}
X^TX &= (V\Sigma^T U^T)(U\Sigma V^T) = V(\Sigma^T\Sigma)V^T \\\\
XX^T &= (U\Sigma V^T)(V\Sigma^T U^T) = U(\Sigma\Sigma^T)U^T
\end{align*}
$$
</div>

These are the decompositions from the spectral theorem applied to <span class="math-inline">\\(X^TX\\)</span> and <span class="math-inline">\\(XX^T\\)</span>. In the first equation, the columns of <span class="math-inline">\\(V\\)</span> are orthonormal eigenvectors of <span class="math-inline">\\(X^TX\\)</span>, and their eigenvalues are the diagonal entries of <span class="math-inline">\\(\Sigma^T\Sigma\\)</span>. In the second, the columns of <span class="math-inline">\\(U\\)</span> are orthonormal eigenvectors of <span class="math-inline">\\(XX^T\\)</span>, and their eigenvalues are the diagonal entries of <span class="math-inline">\\(\Sigma\Sigma^T\\)</span>. Both diagonal matrices have the same nonzero entries <span class="math-inline">\\(\sigma&#95;1^2,\ldots,\sigma&#95;r^2\\)</span>, where <span class="math-inline">\\(r=\operatorname{rank}(X)\\)</span>.


---

## Activity 4: SVD Fundamentals

Suppose the matrix <span class="math-inline">\\(X\\)</span> has the singular value decomposition <span class="math-inline">\\(X=U\Sigma V^T\\)</span> where

<div class="math-display">
$$
U = \begin{bmatrix}0 & 1 \\\\ 1 & 0\end{bmatrix}, \quad \Sigma = \begin{bmatrix}\sigma_1 & 0 & 0 \\\\ 0 & 2 & 0 \end{bmatrix}, \quad V = \begin{bmatrix}1/\sqrt{2} & | & 0 \\\\ 0 & \vec v_2 & 1 \\\\ 1/\sqrt{2} & | & 0 \end{bmatrix}
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
How many rows and columns does <span class="math-inline">\\(X\\)</span> have? What is <span class="math-inline">\\(\text{rank}(X)\\)</span>?

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(X\\)</span> has the same shape as <span class="math-inline">\\(\Sigma\\)</span>, so it has 2 rows and 3 columns. The singular values are in decreasing order, so <span class="math-inline">\\(\sigma&#95;1\geq\sigma&#95;2=2\\)</span>. Both are positive, which gives <span class="math-inline">\\(\operatorname{rank}(X)=2\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Find <span class="math-inline">\\(\vec v&#95;2\\)</span>.

<details markdown="1"><summary>Solution</summary>

The columns of <span class="math-inline">\\(V\\)</span> are orthonormal. Since <span class="math-inline">\\(\vec v&#95;3=\begin{bmatrix}0\\\\1\\\\0\end{bmatrix}\\)</span>, the middle entry of <span class="math-inline">\\(\vec v&#95;2\\)</span> must be zero. And since <span class="math-inline">\\(\vec v&#95;1=\frac{1}{\sqrt{2}}\begin{bmatrix}1\\\\0\\\\1\end{bmatrix}\\)</span>, the first and third entries of <span class="math-inline">\\(\vec v&#95;2\\)</span> must sum to zero. That gives us the direction <span class="math-inline">\\(\begin{bmatrix}1\\\\0\\\\-1\end{bmatrix}\\)</span>.

To turn this direction into a unit vector, divide by its length. The first and third coordinates each contribute <span class="math-inline">\\(1\\)</span> to the squared length, so the length is <span class="math-inline">\\(\sqrt{1^2+0^2+(-1)^2}=\sqrt{2}\\)</span>. Either sign works:

<div class="math-display">
$$
\boxed{\vec v_2=\pm\frac{1}{\sqrt{2}}\begin{bmatrix}1\\\\0\\\\-1\end{bmatrix}}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
Given that the first column of <span class="math-inline">\\(X\\)</span> and third column of <span class="math-inline">\\(X\\)</span> sum to <span class="math-inline">\\(\begin{bmatrix}0 \\\\ 5\end{bmatrix}\\)</span>, find <span class="math-inline">\\(\sigma&#95;1\\)</span>.

<details markdown="1"><summary>Solution</summary>

Multiplying <span class="math-inline">\\(X\\)</span> by <span class="math-inline">\\(\begin{bmatrix}1\\\\0\\\\1\end{bmatrix}\\)</span> adds its first and third columns. The problem tells us exactly what that sum is:

<div class="math-display">
$$
X\begin{bmatrix}1\\\\0\\\\1\end{bmatrix}=\begin{bmatrix}0\\\\5\end{bmatrix}.
$$
</div>

 This input has length <span class="math-inline">\\(\sqrt{2}\\)</span>. The singular value <span class="math-inline">\\(\sigma&#95;1\\)</span> tells us how far <span class="math-inline">\\(X\\)</span> stretches a unit vector in this direction. Dividing the input by <span class="math-inline">\\(\sqrt{2}\\)</span> gives exactly <span class="math-inline">\\(\vec v&#95;1\\)</span>. So the corresponding output is divided by <span class="math-inline">\\(\sqrt{2}\\)</span> as well.

<div class="math-display">
$$
X\vec v_1=\frac{1}{\sqrt{2}}X\begin{bmatrix}1\\\\0\\\\1\end{bmatrix}
=\frac{1}{\sqrt{2}}\begin{bmatrix}0\\\\5\end{bmatrix}
=\frac{5}{\sqrt{2}}\underbrace{\begin{bmatrix}0\\\\1\end{bmatrix}}_{\vec u_1}.
$$
</div>

 Comparing with <span class="math-inline">\\(X\vec v&#95;1=\sigma&#95;1\vec u&#95;1\\)</span> gives <span class="math-inline">\\(\boxed{\sigma&#95;1=5/\sqrt{2}}\\)</span>.
</details>
</div>
</div>

</div>

{% endraw %}
