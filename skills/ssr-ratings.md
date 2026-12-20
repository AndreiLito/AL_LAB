---
name: ssr-ratings
description: >-
  Elicit a Likert rating as text, then map it with semantic similarity.
  Use when he asks about synthetic survey ratings or arXiv 2510.08338.
---

# Semantic similarity ratings

Source: [arXiv:2510.08338](https://arxiv.org/abs/2510.08338), LLMs Reproduce Human Purchase Intent via Semantic Similarity Elicitation of Likert Ratings. Revised 27 October 2025.

Direct numeric ratings from a model bunch up. The paper's method asks for a text answer, then maps that text to a Likert distribution by embedding similarity to reference statements.

1. Use it for a survey-style rating he asked to simulate.
2. Keep the text answer and the mapped rating.
3. Do not present a synthetic rating as a human panel.
4. Do not invent a survey result that was not run.
