
# BrandGuard AI – Initial Integration Plan

## 1. Project Overview

BrandGuard AI is an AI-based brand impersonation detection system that uses visual deep learning to identify possible brand impersonation.

The system analyses uploaded images, detects brand logos, compares them with genuine brand references, and checks business and website legitimacy.

## 2. Team Responsibilities

| Member | Responsibility |
|---|---|
| Putta Renu Sri | Project Lead, GitHub and Integration |
| Shiv Sundar Das | YOLO Logo Detection |
| Chetukuri Karthik | ResNet50 Similarity Matching |
| Kummari Vishnu Vardhan | Business and Website Verification |
| Lokeshwar Reddy | Frontend and Dashboard |
| Narra Ragini | Dataset and Testing |

## 3. System Workflow

1. The user uploads an image through the frontend.
2. The YOLO detection module identifies logos.
3. Detected logo regions are passed to the similarity module.
4. ResNet50 extracts visual features and compares them with genuine brand references.
5. The verification module checks available business and website information.
6. The system combines the outputs.
7. The frontend displays the final assessment.

## 4. Module Structure

- detection/: YOLO logo detection.
- similarity/: ResNet50 similarity matching.
- verification/: Business and website verification.
- frontend/: User interface and dashboard.
- dataset/: Brand logo datasets.
- tests/: Testing and evaluation.
- integration/: Main integration workflow.
- docs/: Project documentation.

## 5. Proposed Module Communication

The following output formats will be discussed and finalised with each module owner:

- Detection: detected brand labels, confidence scores and logo crops.
- Similarity: matched brand and similarity score.
- Verification: business status and website verification status.
- Frontend: image upload and result display.
- Integration: coordinates the complete workflow and combines module outputs.

## 6. GitHub Workflow

The project uses separate branches for individual development.

- main: Stable project version.
- integration: Project integration and coordination.
- detection: YOLO development.
- similarity: ResNet50 development.
- verification: Business and website verification.
- frontend: Frontend development.
- dataset-testing: Dataset and testing.

Team members must commit their work to their assigned branches and submit pull requests for review.

Direct modifications to main should be avoided.

## 7. Integration Strategy

1. Collect and review individual module submissions.
2. Verify that each module works independently.
3. Finalise common input and output formats.
4. Connect the modules in the planned workflow.
5. Test communication between modules.
6. Fix integration issues.
7. Perform complete system testing.

## 8. Project Lead Responsibilities

The project lead will coordinate development, maintain the GitHub repository, monitor team progress, review submitted code, manage integration and maintain project documentation.
