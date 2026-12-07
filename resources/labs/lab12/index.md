---
layout: page
title: "Lab 12: SVD and PCA"
description: "Lab 12: SVD and PCA activities."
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
.lab12-first { color: #0000a6; }
.lab12-second { color: #005959; }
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

# Lab 12: SVD and PCA

**due** by the end of your lab section on Wednesday, December 9th, 2026

<div class="assignment-actions">
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab12/lab12.pdf" target="_blank">View as PDF ✏️</a>
<a class="btn btn-info assignment-pdf-button" href="/resources/labs/lab12/lab12-solutions.pdf" target="_blank">Solutions PDF ✅</a>
</div>

{: .yellow }
<div markdown="1">
Each lab worksheet will contain several activities, some of which will involve writing code and others that will involve writing math on paper. To receive credit for a lab, you must complete all activities and show your lab TA by the end of the lab section.

While you must get checked off by your lab TA **individually**, we encourage you to form groups with 1-2 other students to complete the activities together.
</div>

---

## Activities

- [Activity 1: Outer Products](#activity-1-outer-products)
- [Activity 2: Rotating and Stretching](#activity-2-rotating-and-stretching)
- [Activity 3: PCA Practice](#activity-3-pca-practice)
- [Activity 4: Adjacency Matrices, Revisited](#activity-4-adjacency-matrices-revisited)

---

## Activity 1: Outer Products

Consider the rank-<span class="math-inline">\\(2\\)</span> matrix <span class="math-inline">\\(X=\begin{bmatrix}1 &amp; 1 &amp; 1 \\\\ 1 &amp; -1 &amp; -1\end{bmatrix}\\)</span>.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
Write <span class="math-inline">\\(X\\)</span> as a sum of two rank-1 outer products, e.g. <span class="math-inline">\\(X=\vec x&#95;1 \vec y&#95;1^T + \vec x&#95;2 \vec y&#95;2^T\\)</span>.

<details markdown="1"><summary>Solution</summary>

The second and third columns of <span class="math-inline">\\(X\\)</span> are the same. We can build <span class="math-inline">\\(X\\)</span> in two pieces: one outer product puts that repeated column in positions 2 and 3, and the other fills in column 1.

<div class="math-display">
$$
X =
\class{lab12-first}{\begin{bmatrix}1\\-1\end{bmatrix}\begin{bmatrix}0&1&1\end{bmatrix}}
+
\class{lab12-second}{\begin{bmatrix}1\\1\end{bmatrix}\begin{bmatrix}1&0&0\end{bmatrix}}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Find <span class="math-inline">\\(XX^T\\)</span> and <span class="math-inline">\\(X^TX\\)</span>, and the trace and determinant of each. Use part (a) to find the singular values of <span class="math-inline">\\(X\\)</span>.

<details markdown="1"><summary>Solution</summary>

Multiplying gives

<div class="math-display">
$$
XX^T=\begin{bmatrix}3&-1\\-1&3\end{bmatrix},
\qquad X^TX=\begin{bmatrix}2&0&0\\0&2&2\\0&2&2\end{bmatrix}.
$$
</div>

 Both traces are <span class="math-inline">\\(6\\)</span>. The determinant of <span class="math-inline">\\(XX^T\\)</span> is <span class="math-inline">\\(3\cdot3-(-1)^2=8\\)</span>, and the determinant of <span class="math-inline">\\(X^TX\\)</span> is <span class="math-inline">\\(0\\)</span> because its last two columns are identical.

**Where is the SVD hiding in part (a)?** Look at the two left vectors: their dot product is <span class="math-inline">\\(1-1=0\\)</span>. The two right vectors are orthogonal too. All we have to do is make each vector a unit vector and pull its length out in front:

<div class="math-display">
$$
\begin{align*}
X
&=\class{lab12-first}{\underbrace{2}_{\sigma_1}
\underbrace{\frac{1}{\sqrt{2}}\begin{bmatrix}1\\-1\end{bmatrix}}_{\vec u_1}
\underbrace{\frac{1}{\sqrt{2}}\begin{bmatrix}0&1&1\end{bmatrix}}_{\vec v_1^T}}
+\class{lab12-second}{\underbrace{\sqrt{2}}_{\sigma_2}
\underbrace{\frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix}}_{\vec u_2}
\underbrace{\begin{bmatrix}1&0&0\end{bmatrix}}_{\vec v_2^T}}.
\end{align*}
$$
</div>

The first coefficient is <span class="math-inline">\\(\sqrt{2}\cdot\sqrt{2}=2\\)</span>; the second is <span class="math-inline">\\(\sqrt{2}\cdot1=\sqrt{2}\\)</span>. Since the left vectors are orthonormal and the right vectors are orthonormal, this *is* the SVD written as a sum of outer products. We can read off <span class="math-inline">\\(\boxed{\sigma&#95;1=2,\quad\sigma&#95;2=\sqrt{2}}\\)</span>.

That gives us another way to get the traces and determinants. The eigenvalues of <span class="math-inline">\\(XX^T\\)</span> are <span class="math-inline">\\(\sigma&#95;1^2=4\\)</span> and <span class="math-inline">\\(\sigma&#95;2^2=2\\)</span>, so its trace is <span class="math-inline">\\(4+2=6\\)</span> and its determinant is <span class="math-inline">\\(4\cdot2=8\\)</span>. The <span class="math-inline">\\(3\times3\\)</span> matrix <span class="math-inline">\\(X^TX\\)</span> has one extra eigenvalue of zero, so its trace is <span class="math-inline">\\(4+2+0=6\\)</span> and its determinant is <span class="math-inline">\\(0\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
If <span class="math-inline">\\(X\\)</span> is any <span class="math-inline">\\(n \times d\\)</span> matrix, which of the following are guaranteed to be true, and why? <em>Hint: How does the trace of a matrix relate to its eigenvalues? How are the eigenvalues of <span class="math-inline">\\(XX^T\\)</span> and <span class="math-inline">\\(X^TX\\)</span> related?</em>

<div class="math-display">
$$
\begin{align*}
\text{trace}(XX^T)&=\text{trace}(X^TX)
\\\text{det}(XX^T)&=\text{det}(X^TX)
\end{align*}
$$
</div>

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(XX^T\\)</span> and <span class="math-inline">\\(X^TX\\)</span> share the same **non-zero** eigenvalues. Since the trace is equivalent to the sum of the eigenvalues, the non-zero eigenvalues being the same results in the same sum, as the zero eigenvalues don't affect it. **So, <span class="math-inline">\\(\boldsymbol{\operatorname{trace}(X^TX) = \operatorname{trace}(XX^T)}\\)</span>.**

However, the same is not true for the determinant. In the case where <span class="math-inline">\\(n \neq d\\)</span>, one of <span class="math-inline">\\(XX^T\\)</span> or <span class="math-inline">\\(X^TX\\)</span> will be larger. The larger matrix **must** have a zero eigenvalue because <span class="math-inline">\\(\text{rank}(XX^T) = \text{rank}(X^TX)\\)</span>, so its determinant will be 0. The smaller matrix can be full rank. The matrices in part (b) have determinants of 8 and 0.
</details>

</div>
</div>

</div>

---

## Activity 2: Rotating and Stretching

Suppose <span class="math-inline">\\(X\\)</span> is a <span class="math-inline">\\(5 \times 2\\)</span> matrix with singular value decomposition <span class="math-inline">\\(X=U \Sigma V^T\\)</span>, and that <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span> are the first and second columns of <span class="math-inline">\\(V\\)</span>, respectively. Furthermore, suppose <span class="math-inline">\\(\vec w \in \mathbb{R}^2\\)</span> is a vector such that

<div class="math-display">
$$
\vec w = 3\vec v_1 - \vec v_2
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
Find <span class="math-inline">\\(V^T\vec w\\)</span>.

<details markdown="1"><summary>Solution</summary>

The columns of <span class="math-inline">\\(V\\)</span> are <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span>. So, another way to write <span class="math-inline">\\(\vec w=3\vec v&#95;1-\vec v&#95;2\\)</span> is

<div class="math-display">
$$
\vec w=V\begin{bmatrix}3\\-1\end{bmatrix}.
\qquad\text{Then}\qquad
V^T\vec w=\underbrace{V^TV}_{I}\begin{bmatrix}3\\-1\end{bmatrix}
=\boxed{\begin{bmatrix}3\\-1\end{bmatrix}}.
$$
</div>

 <span class="math-inline">\\(V^T\vec w\\)</span> tells us how to write <span class="math-inline">\\(\vec w\\)</span> as a linear combination of the <span class="math-inline">\\(\vec v&#95;i\\)</span>'s, the right singular vectors of <span class="math-inline">\\(X\\)</span>. Here, the problem already gave us the coefficients!

What if you didn't spot the matrix product? The rows of <span class="math-inline">\\(V^T\\)</span> take dot products with <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span>:

<div class="math-display">
$$
V^T\vec w=\begin{bmatrix}\vec v_1\cdot(3\vec v_1-\vec v_2)\\\vec v_2\cdot(3\vec v_1-\vec v_2)\end{bmatrix}
=\begin{bmatrix}3(1)-0\\3(0)-1\end{bmatrix}
=\begin{bmatrix}3\\-1\end{bmatrix}.
$$
</div>

 Remember, <span class="math-inline">\\(V\\)</span> in <span class="math-inline">\\(X=U\Sigma V^T\\)</span> is an orthogonal matrix, meaning its columns are orthonormal. That's where the <span class="math-inline">\\(1\\)</span>'s and <span class="math-inline">\\(0\\)</span>'s come from: each column has dot product 1 with itself and 0 with the other column.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Suppose <span class="math-inline">\\(X\\)</span>'s two singular values are <span class="math-inline">\\(\sigma&#95;1 = 10\\)</span> and <span class="math-inline">\\(\sigma&#95;2 = 3\\)</span>. Find <span class="math-inline">\\(\Sigma V^T\vec w\\)</span>.

<details markdown="1"><summary>Solution</summary>

<div class="math-display">
$$
\Sigma V^T\vec w =
\begin{bmatrix}10 & 0 \\ 0 & 3 \\ 0 & 0 \\ 0 & 0 \\ 0 & 0\end{bmatrix}
\begin{bmatrix}3 \\ -1\end{bmatrix} =
\begin{bmatrix}30 \\ -3 \\ 0 \\ 0 \\ 0\end{bmatrix}.
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
Let <span class="math-inline">\\(\vec z = \Sigma V^T\vec w\\)</span>. Think of <span class="math-inline">\\(\vec w\\)</span> as 3 steps along <span class="math-inline">\\(\vec v&#95;1\\)</span> and 1 step backwards along <span class="math-inline">\\(\vec v&#95;2\\)</span>. How does <span class="math-inline">\\(X\\)</span> stretch each of those steps? Use the entries of <span class="math-inline">\\(\vec z\\)</span> to explain.

<details markdown="1"><summary>Solution</summary>

Each step in the first direction gets stretched by 10, so the 3 becomes 30. Each step in the second direction gets stretched by 3, so the <span class="math-inline">\\(-1\\)</span> becomes <span class="math-inline">\\(-3\\)</span>. Those two numbers tell us how much of <span class="math-inline">\\(\vec u&#95;1\\)</span> and <span class="math-inline">\\(\vec u&#95;2\\)</span> to take to build the output <span class="math-inline">\\(X\vec w\\)</span>:

<div class="math-display">
$$
\boxed{\vec w=3\vec v_1-\vec v_2}
\quad\xrightarrow{\ \text{multiply by }X\ }\quad
\boxed{X\vec w=30\vec u_1-3\vec u_2}.
$$
</div>

</details>

</div>
</div>

</div>

---

## Recap: Principal Component Analysis ([Chapters 10.3](https://notes.eecs245.org/singular-value-decomposition/best-direction/) and [10.4](https://notes.eecs245.org/singular-value-decomposition/principal-components-analysis/))

<ul class="assignment-list" markdown="1" data-item-count="3">
<li markdown="1">

The goal of **principal component analysis (PCA)** is reducing the dimensionality of a dataset by constructing new features --- called **principal components**.

</li>
<li markdown="1">

These new features are linear combinations of the existing features in the data, and are constructed to **minimize the mean squared orthogonal error** of the data when projected onto the new features.

</li>
<li markdown="1">

As we see in Chapter 10.3, this is equivalent to finding the **directions along which the data is most spread out**.

<div style="text-align: center;">
<img src="imgs/pca_notes_plot2.png" alt="The data in the original coordinates and in principal component coordinates" style="width: 78%; max-width: 100%;">
</div>

The plot on the left shows the direction vectors <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span> which define the first and second principal components, respectively. <span class="math-inline">\\(\vec v&#95;1\\)</span> is the direction that captures the most variability, followed by <span class="math-inline">\\(\vec v&#95;2\\)</span>. Note that <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span> are **orthogonal**, which results in the principal components (new features) being **uncorrelated**, as we see in the plot on the right.

</li>
</ul>

**The "PCA recipe" is as follows:**

<ol class="assignment-list" markdown="1" data-item-count="5" start="1" style="list-style-type: decimal;">
<li markdown="1" value="1">

Starting with an <span class="math-inline">\\(n \times d\\)</span> matrix <span class="math-inline">\\(X\\)</span> of <span class="math-inline">\\(n\\)</span> data points in <span class="math-inline">\\(d\\)</span> dimensions and **mean-center** the data by subtracting the mean of each column from itself. The new matrix is <span class="math-inline">\\(\tilde X\\)</span>.

</li>
<li markdown="1" value="2">

Compute the singular value decomposition of <span class="math-inline">\\(\tilde X\\)</span>: <span class="math-inline">\\(\tilde X = U \Sigma V^T\\)</span>.

</li>
<li markdown="1" value="3">

**The columns of <span class="math-inline">\\(V\\)</span> (rows of <span class="math-inline">\\(V^T\\)</span>) describe the directions of maximal variance in the data!** For instance, the single "best direction" is the eigenvector of <span class="math-inline">\\(\tilde X^T \tilde X\\)</span> with the largest eigenvalue, i.e. <span class="math-inline">\\(\vec v&#95;1\\)</span> in <span class="math-inline">\\(\tilde X = U \Sigma V^T\\)</span>.

</li>
<li markdown="1" value="4">

Principal component (new feature) <span class="math-inline">\\(j\\)</span> comes from multiplying <span class="math-inline">\\(\tilde X\\)</span> by the <span class="math-inline">\\(j\\)</span>-th column of <span class="math-inline">\\(V\\)</span>.

<div class="math-display">
$$
\text{PC}_j = \tilde X \vec v_j = \sigma_j \vec u_j
$$
</div>

</li>
<li markdown="1" value="5">

The variance of the new feature is

<div class="math-display">
$$
\text{Var}(\text{PC}_j) = \frac{\sigma_j^2}{n}
$$
</div>

 The proportion of total variance in <span class="math-inline">\\(\tilde X\\)</span> that is explained by <span class="math-inline">\\(\text{PC}&#95;j\\)</span> is

<div class="math-display">
$$
\text{proportion of variance explained by PC } j = \frac{\sigma_j^2}{\sum_{k=1}^r \sigma_k^2}
$$
</div>

</li>
</ol>

---

## Activity 3: PCA Practice

Suppose <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(B\\)</span>, and <span class="math-inline">\\(C\\)</span> are each <span class="math-inline">\\(100 \times 2\\)</span> matrices, representing <span class="math-inline">\\(n=100\\)</span> points in <span class="math-inline">\\(\mathbb{R}^2\\)</span>. The three datasets are shown in the scatter plots below. (Matrix <span class="math-inline">\\(A\\)</span> is in Plot A, matrix <span class="math-inline">\\(B\\)</span> is in Plot B, and matrix <span class="math-inline">\\(C\\)</span> is in Plot C.)

<div style="text-align: center;">
<img src="imgs/pc-3-plots.png" alt="Scatter plots of datasets A, B, and C" style="width: 88%; max-width: 100%;">
</div>

Assume that <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(B\\)</span>, and <span class="math-inline">\\(C\\)</span> are each already mean-centered.

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
If we applied PCA to each of the above datasets, and created just one principal component in each case, for which dataset would the first principal component have the smallest mean squared orthogonal error --- <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(B\\)</span>, or <span class="math-inline">\\(C\\)</span>?

<details markdown="1"><summary>Solution</summary>

<span class="math-inline">\\(B\\)</span> has a strong negative correlation, with little spread in the perpendicular direction, while <span class="math-inline">\\(A\\)</span> and <span class="math-inline">\\(C\\)</span>'s dominant directions aren't as clear.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Suppose <span class="math-inline">\\(\tilde{X}=U \Sigma V^T\\)</span> is the singular value decomposition of <span class="math-inline">\\(\tilde{X}\\)</span>, and that

<div class="math-display">
$$
\Sigma = \begin{bmatrix}16 & 0 \\ 0 & 4 \\ 0 & 0 \\ \vdots & \vdots \\ 0 & 0 \end{bmatrix}, \quad \underbrace{V = \begin{bmatrix} 2/\sqrt{5} & 1/\sqrt{5} \\ -1/\sqrt{5} & 2/\sqrt{5}\end{bmatrix}}_{\textbf{not } V^T}
$$
</div>

Which dataset is most likely to be <span class="math-inline">\\(\tilde{X}\\)</span> --- <span class="math-inline">\\(A\\)</span>, <span class="math-inline">\\(B\\)</span>, or <span class="math-inline">\\(C\\)</span>?

<details markdown="1"><summary>Solution</summary>

**The answer is <span class="math-inline">\\(B\\)</span>.** The first column of <span class="math-inline">\\(V\\)</span> tells us which way the cloud should stretch: for every 2 units to the right, the long axis goes 1 unit down. That's the tilt we see in Plot <span class="math-inline">\\(B\\)</span>.

How long and thin should the cloud look? The variance of PC <span class="math-inline">\\(j\\)</span> is <span class="math-inline">\\(\sigma&#95;j^2/n\\)</span>, so its standard deviation is <span class="math-inline">\\(\sigma&#95;j/\sqrt n\\)</span>. Visual spread is proportional to the **standard deviation**: it measures a distance along the axis. Here the two standard deviations are <span class="math-inline">\\(16/10=1.6\\)</span> and <span class="math-inline">\\(4/10=0.4\\)</span>. So the cloud should look about **4 times as long as it is wide**, even though the variance along its long axis is 16 times as large.

Each ellipse below extends one standard deviation from the center along each principal direction.

<img src="imgs/tikz-1f407215fa82.png" alt="Ellipses with standard deviation ratios of 1:1, 2:1, and 4:1" style="display: block; margin-left: auto; margin-right: auto; width: 60%; max-width: 100%;">
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
Again, suppose <span class="math-inline">\\(\tilde{X}=U \Sigma V^T\\)</span> is the singular value decomposition of <span class="math-inline">\\(\tilde{X}\\)</span>, and that

<div class="math-display">
$$
\Sigma = \begin{bmatrix}16 & 0 \\ 0 & 4 \\ 0 & 0 \\ \vdots & \vdots \\ 0 & 0 \end{bmatrix}, \quad \underbrace{V = \begin{bmatrix} 2/\sqrt{5} & 1/\sqrt{5} \\ -1/\sqrt{5} & 2/\sqrt{5}\end{bmatrix}}_{\textbf{not } V^T}
$$
</div>

What is the proportion of the total variance in <span class="math-inline">\\(\tilde{X}\\)</span> that is accounted for by the first principal component?

<details markdown="1"><summary>Solution</summary>

<div class="math-display">
$$
\begin{align*}
\displaystyle \frac{\sigma_1^2}{\sigma_1^2 + \sigma_2^2} = \frac{16^2}{16^2 + 4^2} = \frac{256}{272}
\end{align*}
$$
</div>

</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">d)</div>
<div class="assignment-part-content" markdown="1">
Suppose that in the graph of principal component 2 vs. principal component 1 (i.e. with PC 1 on the <span class="math-inline">\\(x\\)</span>-axis and PC 2 on the <span class="math-inline">\\(y\\)</span>-axis), a particular data point is plotted at <span class="math-inline">\\((4, 2)\\)</span>. What is the corresponding point in the original (mean-centered) dataset? Your answer should be a tuple of two numbers, <span class="math-inline">\\((x, y)\\)</span> (or equivalently, a vector in <span class="math-inline">\\(\mathbb{R}^2\\)</span>). <em>Hint: Start by understanding the plot in the PCA recap.</em>

<details markdown="1"><summary>Solution</summary>

There are two ways to approach this problem:

**Option 1: Dot Products and Transformation**

In the PC2 vs PC1 plot in the recap, you may have noticed the coordinates of <span class="math-inline">\\(\vec x&#95;{12}\\)</span> were <span class="math-inline">\\((\vec x&#95;{12} \cdot \vec v&#95;1, \vec x&#95;{12} \cdot \vec v&#95;2)\\)</span>. This comes from multiplying <span class="math-inline">\\(V^T\vec x&#95;{12}\\)</span>:

<div class="math-display">
$$
\begin{align*}
V^T\vec x_{12} &= \begin{bmatrix} \vec v_1^T \\ \vec v_2^T\end{bmatrix}\vec x_{12}
\\&= \begin{bmatrix}  \vec v_1 \cdot \vec x_{12} \\ \vec v_2 \cdot \vec x_{12} \end{bmatrix}
\end{align*}
$$
</div>

If this looks familiar, that's because it's similar to Activity 2(a)! In that part, <span class="math-inline">\\(V^T\vec w\\)</span> gave us the coefficients of <span class="math-inline">\\(\vec w\\)</span> in the basis <span class="math-inline">\\(\lbrace\vec v&#95;1,\vec v&#95;2\rbrace\\)</span>. So, if we know a point's coordinates in <span class="math-inline">\\(\vec v&#95;1, \vec v&#95;2\\)</span> space, we can work backwards to solve for the point's coordinates in <span class="math-inline">\\(x,y\\)</span> space:

<div class="math-display">
$$
\begin{align*}
\begin{bmatrix}4 \\ 2\end{bmatrix} &= \begin{bmatrix}\vec v_1 \cdot \vec w \\ \vec v_2 \cdot \vec w\end{bmatrix}
\\
\\ 4 &= \vec v_1 \cdot \vec w = \frac{2}{\sqrt{5}}w_1 + \frac{-1}{\sqrt{5}}w_2
\\ 2 &= \vec v_2 \cdot \vec w = \frac{1}{\sqrt{5}}w_1 + \frac{2}{\sqrt{5}}w_2
\end{align*}
$$
</div>

Now we have a system of equations to solve for the coordinate of <span class="math-inline">\\(\vec w\\)</span>:

<div class="math-display">
$$
\begin{align*}
4 &= \frac{2}{\sqrt{5}}w_1 + \frac{-1}{\sqrt{5}}w_2
\\2 &=\frac{1}{\sqrt{5}}w_1 + \frac{2}{\sqrt{5}}w_2
\\
\\8 &= \frac{4}{\sqrt{5}}w_1 + \frac{-2}{\sqrt{5}}w_2
\\8+2 &= \frac{4}{\sqrt{5}}w_1 + \frac{1}{\sqrt{5}}w_1 + \frac{-2}{\sqrt{5}}w_2 + \frac{2}{\sqrt{5}}w_2
\\10 &= \frac{5}{\sqrt{5}}w_1
\\w_1 &= \frac{10\sqrt{5}}{5} = 2\sqrt{5}
\\
\\4 &= \frac{2}{\sqrt{5}}(2\sqrt{5}) + \frac{-1}{\sqrt{5}}w_2
\\4 &= 4 + \frac{-1}{\sqrt{5}}w_2
\\w_2&=0
\\
\\ 2 &= \frac{1}{\sqrt{5}}(2\sqrt{5}) + \frac{2}{\sqrt{5}}w_2
\\ 2 &= 2 + \frac{2}{\sqrt{5}}w_2
\\ w_2 &= 0 \quad \checkmark
\\ \vec w &= \begin{bmatrix}2\sqrt{5} \\ 0\end{bmatrix}
\end{align*}
$$
</div>

**Option 2: Thinking in Terms of Linear Combinations**

<span class="math-inline">\\((4, 2)\\)</span> are coefficients in the basis <span class="math-inline">\\(\lbrace \vec v&#95;1, \vec v&#95;2\rbrace\\)</span>. Since we know <span class="math-inline">\\(\vec v&#95;1\\)</span> and <span class="math-inline">\\(\vec v&#95;2\\)</span>'s directions in <span class="math-inline">\\(x,y\\)</span> space, getting the point's coordinates in <span class="math-inline">\\(x,y\\)</span> space just involves computing the linear combination, using the coordinates in <span class="math-inline">\\(\vec v&#95;1, \vec v&#95;2\\)</span> space as coefficients:

<div class="math-display">
$$
\begin{align*}
4 \vec v_1 + 2\vec v_2 &= 4\begin{bmatrix} 2/\sqrt{5} \\ -1/\sqrt{5} \end{bmatrix} + 2\begin{bmatrix} 1/\sqrt{5} \\ 2/\sqrt{5}\end{bmatrix}
\\&= \begin{bmatrix} 8/\sqrt{5} \\ -4/\sqrt{5} \end{bmatrix} + \begin{bmatrix} 2/\sqrt{5} \\ 4/\sqrt{5}\end{bmatrix}
\\&= \begin{bmatrix} 10/\sqrt{5} \\ 0 \end{bmatrix} = \begin{bmatrix} 2\sqrt{5} \\ 0 \end{bmatrix}
\end{align*}
$$
</div>

</details>

</div>
</div>

</div>

---

## Activity 4: Adjacency Matrices, Revisited

In [Chapter 9.3](https://notes.eecs245.org/eigenvalues-and-eigenvectors/markov-chains-adjacency-matrices/), we found the long-run distribution of a Markov chain by solving <span class="math-inline">\\(A\vec x=\vec x\\)</span> and scaling the eigenvector so its components sum to 1. In this activity, we'll explore a Markov chain that has a long-run behavior that is different from what you'd first expect.

Each night, a Wolverine at the Diag or the Big House walks to Zingerman's. From Zingerman's, it chooses the Diag or the Big House with equal probability. In the order Diag, Big House, Zingerman's, the adjacency matrix is

<div class="math-display">
$$
A=\begin{bmatrix}0&0&1/2\\0&0&1/2\\1&1&0\end{bmatrix}.
$$
</div>

<div class="assignment-parts" markdown="1">
<div class="assignment-part" markdown="1">
<div class="assignment-part-label">a)</div>
<div class="assignment-part-content" markdown="1">
First, try the familiar approach. Find <span class="math-inline">\\(\vec x^\ast\\)</span> such that <span class="math-inline">\\(A\vec x^\ast=\vec x^\ast\\)</span> and the components of <span class="math-inline">\\(\vec x^\ast\\)</span> sum to 1. Using that distribution, what would you predict for the probability that the Wolverine is at Zingerman's on night 100?

<details markdown="1"><summary>Solution</summary>

Write <span class="math-inline">\\(\vec x^\ast=\left[\begin{smallmatrix}a \\\\ b \\\\ c\end{smallmatrix}\right]\\)</span>. Then <span class="math-inline">\\(A\vec x^\ast=\vec x^\ast\\)</span> gives <span class="math-inline">\\(c/2=a\\)</span>, <span class="math-inline">\\(c/2=b\\)</span>, and <span class="math-inline">\\(a+b=c\\)</span>. Since <span class="math-inline">\\(a+b+c=1\\)</span>, we get <span class="math-inline">\\(2c=1\\)</span>. This gives <span class="math-inline">\\(\vec x^\ast=\left[\begin{smallmatrix}1/4 \\\\ 1/4 \\\\ 1/2\end{smallmatrix}\right]\\)</span>. This approach predicts a probability of <span class="math-inline">\\(1/2\\)</span>.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">b)</div>
<div class="assignment-part-content" markdown="1">
Now check your prediction. Suppose the Wolverine starts at Zingerman's on night 0. Where can it be on night 1? What about night 2? Use that pattern to write down <span class="math-inline">\\(A^{100}\vec x&#95;0\\)</span> and <span class="math-inline">\\(A^{101}\vec x&#95;0\\)</span>. What happens to <span class="math-inline">\\(A^k\vec x&#95;0\\)</span> as <span class="math-inline">\\(k\\)</span> grows?

<details markdown="1"><summary>Solution</summary>

On odd nights the Wolverine is equally likely to be at the Diag or the Big House. On even nights it is back at Zingerman's with probability 1. So <span class="math-inline">\\(A^{100}\vec x&#95;0=\left[\begin{smallmatrix}0 \\\\ 0 \\\\ 1\end{smallmatrix}\right]\\)</span> and <span class="math-inline">\\(A^{101}\vec x&#95;0=\left[\begin{smallmatrix}1/2 \\\\ 1/2 \\\\ 0\end{smallmatrix}\right]\\)</span>. The state vectors keep alternating.
</details>

</div>
</div>

<div class="assignment-part" markdown="1">
<div class="assignment-part-label">c)</div>
<div class="assignment-part-content" markdown="1">
What happened to the convergence argument from [Chapter 9.3](https://notes.eecs245.org/eigenvalues-and-eigenvectors/markov-chains-adjacency-matrices/#the-dominant-eigenvalue)? Find all eigenvalues of <span class="math-inline">\\(A\\)</span>, and explain the behavior you're seeing.

<details markdown="1"><summary>Solution</summary>

Part (a) gives us the eigenvalue <span class="math-inline">\\(1\\)</span>. The first two columns of <span class="math-inline">\\(A\\)</span> are identical, so <span class="math-inline">\\(A\\)</span> is not invertible and <span class="math-inline">\\(0\\)</span> is another eigenvalue. The trace is <span class="math-inline">\\(0\\)</span>, so the three eigenvalues must sum to <span class="math-inline">\\(0\\)</span>. That makes the remaining eigenvalue <span class="math-inline">\\(-1\\)</span>.

We know what <span class="math-inline">\\(A\\)</span> does to <span class="math-inline">\\(\vec x^\ast\\)</span>: it leaves it fixed. Let's write our starting distribution as <span class="math-inline">\\(\vec x&#95;0=\vec x^\ast+\vec x&#95;2\\)</span> so we can track just the part that changes. What do we have to add to <span class="math-inline">\\(\vec x^\ast\\)</span> to get <span class="math-inline">\\(\vec x&#95;0\\)</span>? Subtracting <span class="math-inline">\\(\vec x^\ast\\)</span> from both sides gives

<div class="math-display">
$$
\vec x_2=\vec x_0-\vec x^\ast
=\begin{bmatrix}0\\0\\1\end{bmatrix}-\begin{bmatrix}1/4\\1/4\\1/2\end{bmatrix}
=\begin{bmatrix}0-1/4\\0-1/4\\1-1/2\end{bmatrix}
=\frac14\begin{bmatrix}-1\\-1\\2\end{bmatrix}.
$$
</div>

 What happens to this difference after one night? Multiplying by <span class="math-inline">\\(A\\)</span> gives <span class="math-inline">\\(A\vec x&#95;2=\frac14\left[\begin{smallmatrix}1\\\\1\\\\-2\end{smallmatrix}\right]=-\vec x&#95;2\\)</span>. So the difference is an eigenvector for <span class="math-inline">\\(-1\\)</span>! Now we can see what happens after <span class="math-inline">\\(k\\)</span> nights:

<div class="math-display">
$$
A^k\vec x_0=A^k\vec x^\ast+A^k\vec x_2=\vec x^\ast+(-1)^k\vec x_2.
$$
</div>

 In Chapter 9.3 the difference shrank to zero. Here it flips sign each night and keeps its magnitude, giving the two distributions we saw in part (b).
</details>
</div>
</div>

</div>

{% endraw %}
