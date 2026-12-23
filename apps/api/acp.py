import json
import sys


def handle_message(message: dict) -> dict | None:
    if "id" not in message:
        return None
    method = message.get("method")
    request_id = message.get("id")
    if method == "initialize":
        result = {"protocolVersion": 1, "capabilities": {"tools": True}}
    elif method == "session/new":
        result = {"sessionId": "rishi-session"}
    elif method == "session/prompt":
        prompt = message.get("params", {}).get("prompt", "")
        result = {
            "stopReason": "end_turn",
            "messages": [
                {
                    "role": "assistant",
                    "content": [
                        {"type": "text", "text": f"rishi-agent received: {prompt}"}
                    ],
                }
            ],
        }
    elif method == "session/cancel":
        result = {}
    else:
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "error": {"code": -32601, "message": "Method not found"},
        }
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = handle_message(message)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
