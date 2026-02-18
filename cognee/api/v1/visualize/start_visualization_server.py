from cognee.shared.utils import start_visualization_server
from typing import Callable

def visualization_server(port) -> Callable:
    """
    Start a visualization server on the specified port.

    Args:
        port (int): The port number to run the server on

    Returns:
        callable: A shutdown function that can be called to stop the server

    Raises:
        ValueError: If port is not a valid port number
    """
    return start_visualization_server(port=port)
