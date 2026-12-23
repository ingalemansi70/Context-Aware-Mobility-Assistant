# Project Boundaries

## 1. Introduction

This document defines the intended users, proposed functionality and limitations of the Context-Aware Mobility Assistant.

It establishes the boundaries of the project to ensure that the proposed system remains practical, achievable and aligned with the available development resources and project timeline.

## 2. Target Users

The proposed system is primarily intended for:

### 2.1 Visually Impaired Individuals

People with visual impairments who may require accessible information about surrounding objects, environmental text and relative object positions.

### 2.2 Individuals Requiring Environmental Assistance

Individuals who may benefit from audio-based information about their immediate surroundings.

### 2.3 Accessibility Organisations

Organisations and initiatives interested in exploring AI-powered assistive technologies.

## 3. Proposed System Functionality

The system is expected to provide the following features:

### 3.1 Object Detection
Identify supported objects using an AI-based computer vision model.

### 3.2 Text Recognition
Extract readable text from environmental images using OCR.

### 3.3 Spatial Positioning
Estimate whether detected objects are located towards the left, centre or right region of the camera frame.

### 3.4 Voice Assistance
Convert relevant detection results and recognised text into spoken feedback.

### 3.5 Context-Aware Processing
Prioritise relevant environmental information to avoid overwhelming users with unnecessary notifications.

### 3.6 Mobile Application Integration
Provide access to the proposed assistance features through a common mobile application.

## 4. Project Limitations

The proposed system may have the following limitations:

### 4.1 Detection Accuracy
Object detection accuracy may vary depending on lighting, camera quality, object size and environmental conditions.

### 4.2 OCR Accuracy
Unclear images, unusual fonts, low contrast and camera movement may affect text recognition.

### 4.3 Spatial Positioning
The left, centre and right classification provides relative image-based positioning. It does not guarantee accurate physical distance measurement.

### 4.4 Processing Requirements
Running multiple AI modules may require significant processing resources and may affect mobile device performance.

### 4.5 Audio Feedback
Excessive or delayed voice notifications may reduce the usefulness of the system.

### 4.6 Environmental Conditions
Crowded locations, poor lighting and overlapping objects may affect system performance.

### 4.7 Safety and Reliability
The system cannot guarantee safe navigation or detect every obstacle. It is designed to supplement existing mobility aids and should not replace a white cane, guide dog or other established assistance methods.

## 5. Out-of-Scope Features

The following features are not guaranteed within the initial project scope:

- Fully autonomous navigation without human supervision.
- Guaranteed obstacle avoidance.
- Accurate three-dimensional environmental mapping.
- Guaranteed physical distance measurement using ordinary camera positioning alone.
- Medical diagnosis or treatment.
- Complete recognition of every object or text format.
- Guaranteed operation in every environmental condition.

## 6. Project Constraints

The development process may be affected by:

- Availability of suitable datasets and trained AI models.
- Hardware processing capabilities.
- Mobile application compatibility.
- Development time and team resources.
- Integration requirements of individual AI modules.
- Accuracy and performance of selected technologies.

## 7. Project Boundaries Summary

| Category | Defined boundary |
|---|---|
| Primary users | Visually impaired individuals |
| Platform | Proposed mobile application |
| Main input | Camera-based environmental images |
| Processing | AI and computer vision |
| Main features | Object detection, OCR and spatial positioning |
| Output | Voice-based feedback |
| Main purpose | Environmental awareness assistance |
| Safety boundary | Supplements, not replaces, established mobility aids |

## 8. Conclusion

The Context-Aware Mobility Assistant focuses on providing accessible environmental information through an integrated AI-powered mobile application.

The defined boundaries establish what the proposed system intends to achieve, who may benefit from it and which capabilities remain outside its initial scope.

These boundaries will guide the group's technical decisions, development priorities and project evaluation.