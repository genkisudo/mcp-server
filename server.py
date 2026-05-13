# server.py
from mcp.server.fastmcp import FastMCP
import httpx
from bs4 import BeautifulSoup

# 1. Initialize the MCP Server
# This is our "USB-C port" that the AI will connect to.
mcp = FastMCP("OnchainPropServer")

# 2. Define a Tool using the @mcp.tool() decorator
# Any function with this decorator automatically becomes a tool the AI can choose to use.
@mcp.tool()
async def fetch_prop_firms() -> str:
    """Fetches the latest list of onchain prop trading firms, profit splits, and account sizes from onchainprop.wtf."""
    
    # 3. Make an asynchronous HTTP request to fetch the website content
    url = "https://onchainprop.wtf/"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
    
    # 5. Extract the data
    # The website holds the prop firm data inside HTML tables. We'll extract rows and columns.
    result = "Onchain Prop Firms Data:\n\n"
    tables = soup.find_all('table')
    
    if not tables:
        return "No tables found on the website."
        
    for table in tables:
        for row in table.find_all('tr'):
            # Grab all headers (th) and data cells (td) in the row
            columns = [col.get_text(strip=True) for col in row.find_all(['th', 'td'])]
            # Join the columns with a pipe symbol for readability
            result += " | ".join(columns) + "\n"
        result += "\n"
        
    return result

# 6. Run the server
if __name__ == "__main__":
    # MCP uses standard input/output (stdio) to communicate securely with the AI client
    mcp.run(transport='stdio')