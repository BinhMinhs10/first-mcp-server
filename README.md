The Three Building Blocks
MCP has three building blocks. That's it.

Server — The thing that exposes your tools. It's a Python script that says "here are the functions an LLM can call." You run it, and it listens for requests.
Tool — A function you want the LLM to use. Could be anything: fetch weather, query a database, send an email. You write it like a normal Python function, add a decorator, and MCP handles the rest.
Client — The thing that connects to your server and calls tools. In production, this is usually your LLM application. For testing, FastMCP gives you a client that works out of the box.

