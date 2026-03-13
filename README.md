# Grant Recommendation Engine

A lightweight Python prototype for recommending philanthropic grants based on textual similarity.

The system analyzes grant descriptions and identifies relevant projects based on keyword overlap.

## Overview

Organizations managing global philanthropy initiatives often need tools that help identify relevant grants and projects across large datasets.

This project demonstrates a simple recommendation engine that processes unstructured text and ranks grants according to similarity with a user query.

## Features

- Text tokenization
- Keyword similarity scoring
- Grant recommendation ranking
- Simple dataset simulation

## How to run

python recommend.py

## Example

Query:

projects improving healthcare services in poor communities

Output:

Healthcare Improvement in Rural Areas
Education Access Initiative
Clean Water Program

## Technologies

- Python
- JSON data processing
- Basic NLP techniques

## Possible Extensions

- TF-IDF similarity
- vector embeddings
- integration with REST APIs
- ML-based recommendation models