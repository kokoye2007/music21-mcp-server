#!/usr/bin/env python3
"""
Music21 MCP Server - Gemini CLI Optimized Version

Fast startup for Gemini CLI MCP integration by deferring heavy initialization.

Key optimizations:
- Lazy initialization of core service (only when first tool is called)
- Minimal imports at startup
- Reduced logging during discovery

Usage:
    python -m music21_mcp.server_gemini
"""

import logging

# Try to import FastMCP 2.x
try:
    from fastmcp import FastMCP

    HAS_MCP = True
except ImportError:
    HAS_MCP = False

    class _FastMCP:
        def __init__(self, *args, **kwargs):
            raise ImportError("FastMCP package not installed")

    FastMCP = _FastMCP  # type: ignore

# Configure logging - keep it minimal for fast startup
logging.basicConfig(
    level=logging.WARNING,
    format="%(levelname)s: %(message)s"
)
logger = logging.getLogger(__name__)

# Create FastMCP server - this is fast
mcp: FastMCP = FastMCP("Music21 MCP Server")

# Lazy initialization flag
_core_service = None
_adapter = None


def _get_adapter():
    """Lazy initialization of MCP adapter"""
    global _adapter, _core_service
    
    if _adapter is None:
        logger.info("Initializing Music21 MCP adapter (first call)...")
        from .adapters.mcp_adapter import MCPAdapter
        _adapter = MCPAdapter()
        logger.info(f"Music21 MCP adapter ready - {_adapter.mcp_version}")
    
    return _adapter


# Register lightweight tools with lazy initialization

@mcp.tool()
async def import_score(score_id: str, source: str, source_type: str = "corpus"):
    """Import a score from corpus, file, or URL"""
    adapter = _get_adapter()
    return await adapter.import_score(score_id, source, source_type)


@mcp.tool()
async def list_scores():
    """List all imported scores"""
    adapter = _get_adapter()
    return await adapter.list_scores()


@mcp.tool()
async def score_info(score_id: str):
    """Get detailed information about a score"""
    adapter = _get_adapter()
    return await adapter.score_info(score_id)


@mcp.tool()
async def export_score(score_id: str, format: str = "musicxml"):
    """Export a score to MusicXML, MIDI, PDF, etc."""
    adapter = _get_adapter()
    return await adapter.export_score(score_id, format)


@mcp.tool()
async def delete_score(score_id: str):
    """Delete a score from memory"""
    adapter = _get_adapter()
    return await adapter.delete_score(score_id)


@mcp.tool()
async def key_analysis(score_id: str):
    """Analyze the musical key of a score"""
    adapter = _get_adapter()
    return await adapter.key_analysis(score_id)


@mcp.tool()
async def chord_analysis(score_id: str):
    """Analyze chord progressions"""
    adapter = _get_adapter()
    return await adapter.chord_analysis(score_id)


@mcp.tool()
async def harmony_analysis(score_id: str, analysis_type: str = "roman"):
    """Harmony analysis with Roman numerals or functional analysis"""
    adapter = _get_adapter()
    return await adapter.harmony_analysis(score_id, analysis_type)


@mcp.tool()
async def voice_leading_analysis(score_id: str):
    """Analyze voice leading patterns and detect errors"""
    adapter = _get_adapter()
    return await adapter.voice_leading_analysis(score_id)


@mcp.tool()
async def pattern_recognition(score_id: str, pattern_type: str = "melodic"):
    """Recognize melodic, rhythmic, or harmonic patterns"""
    adapter = _get_adapter()
    return await adapter.pattern_recognition(score_id, pattern_type)


@mcp.tool()
async def harmonize_melody(score_id: str, style: str = "classical", voice_parts: int = 4):
    """Generate harmonization in classical, jazz, pop, or modal style"""
    adapter = _get_adapter()
    return await adapter.harmonize_melody(score_id, style, voice_parts)


@mcp.tool()
async def generate_counterpoint(score_id: str, species: int = 1, voice_position: str = "above"):
    """Generate species counterpoint (1-5)"""
    adapter = _get_adapter()
    return await adapter.generate_counterpoint(score_id, species, voice_position)


@mcp.tool()
async def imitate_style(
    score_id: str | None = None,
    composer: str | None = None,
    generation_length: int = 16,
    complexity: str = "medium",
):
    """Generate music in the style of Bach, Mozart, Chopin, or Debussy"""
    adapter = _get_adapter()
    return await adapter.imitate_style(score_id, composer, generation_length, complexity)


@mcp.tool()
async def health_check():
    """Check server health status"""
    adapter = _get_adapter()
    compatibility = adapter.check_protocol_compatibility()
    return {
        "status": "healthy",
        "server": "Music21 MCP Server",
        "adapter_version": compatibility.get("supported_version", "unknown"),
        "tools_available": len(adapter.get_supported_tools()),
    }


def main():
    """Main entry point"""
    if not HAS_MCP:
        logger.error("MCP package not available. Install with: pip install mcp")
        return

    logger.info("🎵 Music21 MCP Server - Gemini Optimized")
    logger.info("📊 13 music analysis tools ready")
    logger.info("⚡ Fast startup with lazy initialization")
    logger.info("🚀 Starting server...")

    try:
        mcp.run()
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise


if __name__ == "__main__":
    main()
