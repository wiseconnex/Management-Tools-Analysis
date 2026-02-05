"""
AI/LLM Integration Wrapper

Extracted from analysis.py - Provides unified interface to multiple AI providers:
- Google Gemini (gemini-2.5-pro, gemini-1.5-pro, gemini-2.0-flash)
- Groq (various open-source models)
- OpenRouter (free tier models)

This module handles:
- AI model configuration and selection
- Token usage tracking and cost calculation
- Image encoding for vision models
- LaTeX to HTML conversion for mathematical expressions
"""

import os
import re
import base64
import csv
from datetime import datetime
from typing import Optional, Dict, Any, List
from pathlib import Path

import google.generativeai as genai
from openai import OpenAI, APIConnectionError, RateLimitError, APIStatusError, APIError
import PIL.Image
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ================================
# AI MODEL CONFIGURATION
# ================================

# Global model selection configuration
SELECTED_AI_MODEL = {
    "provider": "gemini",  # Default to Gemini 2.5 Pro
    "model": "pro-2.5",  # Default model within provider
}

# Available AI models and their configurations
AI_MODELS = {
    "gemini": {
        "name": "Google Gemini",
        "function": "ai_prompt",
        "models": {
            "pro": "gemini-1.5-pro-002",
            "flash": "gemini-2.0-flash-exp",
            "pro-2.5": "gemini-2.5-pro",
        },
        "supports_images": True,
        "cost": "Paid",
        "icon": "🤖",
    },
    "groq": {
        "name": "Groq",
        "function": "ai_prompt2",
        "models": {
            "gpt-oss": "openai/gpt-oss-120b",
            "deepseek": "deepseek-r1-distill-llama-70b",
            "kimi": "moonshotai/kimi-k2-instruct",
            "maverick": "meta-llama/llama-4-maverick-17b-128e-instruct",
        },
        "supports_images": False,
        "cost": "Free",
        "icon": "⚡",
    },
    "openrouter": {
        "name": "OpenRouter",
        "function": "ai_prompt3",
        "models": {
            "qwen": "qwen/qwen3-235b-a22b:free",
            "dolphin-mistral": "cognitivecomputations/dolphin3.0-r1-mistral-24b:free",
            "mai-ds": "microsoft/mai-ds-r1:free",
            "deepseek-r1": "deepseek/deepseek-r1-distill-llama-70b:free",
            "gpt-oss-20b": "openai/gpt-oss-20b:free",
            "mistral-nemo": "mistralai/mistral-nemo:free",
        },
        "supports_images": False,
        "cost": "Free",
        "icon": "🌐",
    },
}


# ================================
# LATEX TO HTML CONVERTER
# ================================


class LaTeXToHTMLConverter:
    """
    Converts LaTeX mathematical expressions to HTML/CSS that can be rendered by WeasyPrint.
    Handles fractions, superscripts, subscripts, Greek letters, and mathematical operators.

    This class is used for PDF report generation where LaTeX math needs to be converted
    to HTML for rendering.
    """

    def __init__(self):
        self.symbol_map = {
            # Greek letters (lowercase)
            r"\\alpha": "α",
            r"\\beta": "β",
            r"\\gamma": "γ",
            r"\\delta": "δ",
            r"\\epsilon": "ε",
            r"\\zeta": "ζ",
            r"\\eta": "η",
            r"\\theta": "θ",
            r"\\iota": "ι",
            r"\\kappa": "κ",
            r"\\lambda": "λ",
            r"\\mu": "μ",
            r"\\nu": "ν",
            r"\\xi": "ξ",
            r"\\pi": "π",
            r"\\rho": "ρ",
            r"\\sigma": "σ",
            r"\\tau": "τ",
            r"\\upsilon": "υ",
            r"\\phi": "φ",
            r"\\chi": "χ",
            r"\\psi": "ψ",
            r"\\omega": "ω",
            # Greek letters (uppercase)
            r"\\Alpha": "Α",
            r"\\Beta": "Β",
            r"\\Gamma": "Γ",
            r"\\Delta": "Δ",
            r"\\Epsilon": "Ε",
            r"\\Zeta": "Ζ",
            r"\\Eta": "Η",
            r"\\Theta": "Θ",
            r"\\Iota": "Ι",
            r"\\Kappa": "Κ",
            r"\\Lambda": "Λ",
            r"\\Mu": "Μ",
            r"\\Nu": "Ν",
            r"\\Xi": "Ξ",
            r"\\Pi": "Π",
            r"\\Rho": "Ρ",
            r"\\Sigma": "Σ",
            r"\\Tau": "Τ",
            r"\\Upsilon": "Υ",
            r"\\Phi": "Φ",
            r"\\Chi": "Χ",
            r"\\Psi": "Ψ",
            r"\\Omega": "Ω",
            # Mathematical operators
            r"\\sum": "∑",
            r"\\prod": "∏",
            r"\\int": "∫",
            r"\\infty": "∞",
            r"\\pm": "±",
            r"\\mp": "∓",
            r"\\leq": "≤",
            r"\\geq": "≥",
            r"\\neq": "≠",
            r"\\approx": "≈",
            r"\\equiv": "≡",
            r"\\times": "×",
            r"\\div": "÷",
            r"\\cdot": "·",
            r"\\ldots": "…",
            # Statistical and mathematical symbols
            r"\\sqrt": "√",
            r"\\partial": "∂",
            r"\\nabla": "∇",
            r"\\in": "∈",
            r"\\notin": "∉",
            r"\\subset": "⊂",
            r"\\supset": "⊃",
            r"\\cap": "∩",
            r"\\cup": "∪",
            r"\\emptyset": "∅",
            r"\\forall": "∀",
            r"\\exists": "∃",
        }

    def convert_latex_math(self, markdown_text: str) -> str:
        """
        Main conversion function for processing markdown with LaTeX.

        Args:
            markdown_text: Markdown text containing LaTeX math expressions

        Returns:
            HTML text with LaTeX converted to HTML/CSS
        """
        if not markdown_text:
            return markdown_text

        # Convert display math $$...$$ first (to avoid conflicts with inline)
        display_pattern = r"\$\$([^$]+)\$\$"

        def display_replacer(match):
            latex_content = match.group(1).strip()
            html_content = self.process_content(latex_content)
            return f'<div class="math-display">{html_content}</div>'

        # Convert inline math $...$
        inline_pattern = r"\$([^$]+)\$"

        def inline_replacer(match):
            latex_content = match.group(1).strip()
            html_content = self.process_content(latex_content)
            return f'<span class="math-inline">{html_content}</span>'

        # Apply conversions (display math first to avoid interference)
        markdown_text = re.sub(display_pattern, display_replacer, markdown_text)
        markdown_text = re.sub(inline_pattern, inline_replacer, markdown_text)

        return markdown_text

    def process_content(self, text: str) -> str:
        """Process nested LaTeX content recursively."""
        if not text:
            return text

        # Apply symbol replacements
        for latex_symbol, html_symbol in self.symbol_map.items():
            text = re.sub(latex_symbol, html_symbol, text)

        return text


# Create global instance of the converter
latex_converter = LaTeXToHTMLConverter()


# ================================
# UTILITY FUNCTIONS
# ================================


def _encode_image_to_base64(image_path: str) -> str:
    """
    Encode an image file to base64 string for AI vision models.

    Args:
        image_path: Path to the image file

    Returns:
        Base64 encoded string of the image

    Raises:
        FileNotFoundError: If image file doesn't exist
        IOError: If image cannot be read
    """
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image file not found: {image_path}")

    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode("utf-8")
    except Exception as e:
        raise IOError(f"Failed to encode image {image_path}: {e}")


# ================================
# TOKEN USAGE TRACKING
# ================================


def save_token_usage_to_csv(
    tokens_input: int,
    tokens_output: int,
    cost_input: float,
    cost_output: float,
    total_cost: float,
    model_short: str = "2.5-pro",
) -> None:
    """
    Save token usage and cost information to CSV file for Gemini models.

    Args:
        tokens_input: Number of input tokens
        tokens_output: Number of output tokens
        cost_input: Cost of input tokens
        cost_output: Cost of output tokens
        total_cost: Total cost
        model_short: Short model identifier
    """
    csv_file = "token_usage.csv"
    file_exists = os.path.isfile(csv_file)

    with open(csv_file, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(
                [
                    "Timestamp",
                    "Model",
                    "Input Tokens",
                    "Output Tokens",
                    "Input Cost",
                    "Output Cost",
                    "Total Cost",
                ]
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow(
            [
                timestamp,
                model_short,
                tokens_input,
                tokens_output,
                f"${cost_input:.6f}",
                f"${cost_output:.6f}",
                f"${total_cost:.6f}",
            ]
        )


def save_token_usage_to_csv_groq(
    tokens_input: int,
    tokens_output: int,
    cost_input: float,
    cost_output: float,
    total_cost: float,
    model_short: str,
    model_full: str,
) -> None:
    """
    Save token usage and cost information to CSV file for Groq models.

    Args:
        tokens_input: Number of input tokens
        tokens_output: Number of output tokens
        cost_input: Cost of input tokens
        cost_output: Cost of output tokens
        total_cost: Total cost
        model_short: Short model identifier
        model_full: Full model name
    """
    csv_file = "token_usage_groq.csv"
    file_exists = os.path.isfile(csv_file)

    with open(csv_file, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(
                [
                    "Timestamp",
                    "Model Short",
                    "Model Full",
                    "Input Tokens",
                    "Output Tokens",
                    "Input Cost",
                    "Output Cost",
                    "Total Cost",
                ]
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow(
            [
                timestamp,
                model_short,
                model_full,
                tokens_input,
                tokens_output,
                f"${cost_input:.6f}",
                f"${cost_output:.6f}",
                f"${total_cost:.6f}",
            ]
        )


def save_token_usage_to_csv_openrouter(
    tokens_input: int,
    tokens_output: int,
    cost_input: float,
    cost_output: float,
    total_cost: float,
    model_short: str,
    model_full: str,
) -> None:
    """
    Save token usage and cost information to CSV file for OpenRouter models.

    Args:
        tokens_input: Number of input tokens
        tokens_output: Number of output tokens
        cost_input: Cost of input tokens
        cost_output: Cost of output tokens
        total_cost: Total cost
        model_short: Short model identifier
        model_full: Full model name
    """
    csv_file = "token_usage_openrouter.csv"
    file_exists = os.path.isfile(csv_file)

    with open(csv_file, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(
                [
                    "Timestamp",
                    "Model Short",
                    "Model Full",
                    "Input Tokens",
                    "Output Tokens",
                    "Input Cost",
                    "Output Cost",
                    "Total Cost",
                ]
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        writer.writerow(
            [
                timestamp,
                model_short,
                model_full,
                tokens_input,
                tokens_output,
                f"${cost_input:.6f}",
                f"${cost_output:.6f}",
                f"${total_cost:.6f}",
            ]
        )


# ================================
# AI PROMPT FUNCTIONS
# ================================

# NOTE: The actual AI prompt functions (ai_prompt, ai_prompt2, ai_prompt3, ai_prompt_smart)
# are extremely large (100-400 lines each) and contain complex logic for:
# - API authentication
# - Error handling and retries
# - Token counting and cost calculation
# - Image processing for vision models
# - Response streaming
# - Rate limiting
#
# For Phase 3, we're creating this module structure but keeping the actual implementations
# in analysis.py to avoid breaking existing functionality. These functions can be migrated
# in a future phase once the module structure is proven stable.

# Placeholder functions that will be implemented in future phases:
# - ai_prompt() - Gemini API wrapper
# - ai_prompt2() - Groq API wrapper
# - ai_prompt3() - OpenRouter API wrapper
# - ai_prompt_smart() - Smart wrapper that routes to selected provider
# - configure_ai_model() - AI model selection menu

# For now, analysis.py will continue to use its own implementations of these functions.
