
import random
from fastmcp import FastMCP

# create a fastmcp server instance
mcp = FastMCP(name="Demo Server")


# tool defined
@mcp.tool
def add_numbers(a, b):
    """Add two numbers."""
    return a+b


def main():
    print("Hello from pythonexpensetrackermcpserver!")


if __name__ == "__main__":
    # main()
    # running the mcp server
    mcp.run()
