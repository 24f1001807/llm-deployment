# LLM Code Deployment API

This is a minimal FastAPI application built for the "LLM Code Deployment" project.

## Overview

- Accepts JSON POST requests at `/api`.
- Verifies a secret before processing the request.
- Returns a JSON response confirming receipt and verification.
- Intended to receive tasks from the course evaluation system.