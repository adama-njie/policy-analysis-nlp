# Policy NLP Pipeline

### Policy NLP Pipeline for Entity Extraction, Summarization, and Policy Text Analysis

This project builds a modular NLP system for analyzing public policy
documents, regulatory updates, government reports, and political
discourse. It uses a mix of rule-based and statistical NLP to extract
key entities, summarize long texts, and highlight relationships between
actors, programs, indicators, and policy goals.

The pipeline is designed to support policy monitoring, impact
assessment, and research in climate and energy regulation.

## Project Goals

Policy documents are full of references to institutions, programs,
energy technologies, and targets. These terms vary across documents,
regions, and writing styles. The goal is to create a system that can
automatically:

-   Identify important policy-related entities
-   Summarize long technical or political texts
-   Highlight relationships such as who proposes what, and what the
    expected impacts are
-   Help analysts move from raw text to structured insight

This project combines SpaCy, custom rule-based patterns, and
transformer-based models to make these tasks easier and more efficient.

## Core Features

### 1. Custom Entity Recognition

Detects entities across six categories using TSV-based lists:

-   POLICY
-   GOVERNMENT BODIES
-   STAKEHOLDER
-   INDICATOR
-   PROGRAM
-   ENERGY_CARRIER

The EntityRuler generates spelling and capitalization variants
automatically, so the system captures acronyms, lower-case versions, and
shortened forms of long names.

### 2. Summarization

A transformer-based module (BART-Large-CNN) generates concise summaries
of long regulatory or policy texts.

### 3. Subject--Object Extraction

Using SpaCy's dependency parser, the system pulls out basic
relationships such as:

-   institutions taking action
-   sectors or targets affected

### 4. Keyword-in-Context (KWIC)

Shows how key terms appear across a document.

### 5. Modular Design

Code is split into small, reusable components.

## Project Architecture

    Input text → Preprocessing → EntityRuler → spaCy NLP → Analysis Modules → Outputs

## Getting Started

### 1. Install Requirements

    pip install spacy transformers pandas
    python -m spacy download en_core_web_sm

### 2. Add your data

Place your TSV files inside the data/ folder.

### 3. Run the Pipeline

    python main.py

## Use Cases

Useful for policy research, climate and energy regulation,
socio-economic analysis, and discourse monitoring.

## Future Extensions

-   Topic modeling
-   Semantic search
-   Relationship graphs
-   Cross-document entity linking
