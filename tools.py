from fastmcp import FastMCP

mcp = FastMCP(name="UtilityServer")

@mcp.tool
def convert_usd_to_eur(amount: float, rate: float = 0.91) -> float:
    """Converts a given amount in USD to EUR using the provided rate."""
    return round(amount * rate, 2)