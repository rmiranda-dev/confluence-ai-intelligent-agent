"""
Shared-Core Module
==================
Modular Monolith containing business logic used by BOTH tracks.

Architecture: Modular Monolith (NOT Microservices)
- Direct Python function calls (no HTTP/network overhead)
- 80% code reuse between hackathon and production tracks
- Easy to refactor, debug, and test

Modules:
- content_analysis: Page quality scoring and analysis
- link_detection: Link health checking and repair
- recommendations: Actionable recommendation generation
- utils: Shared utilities and helpers
"""

__version__ = "0.1.0"
__author__ = "GMW LLC"

# Module imports will be added as we build components
