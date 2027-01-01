# Proves the safety cap works, using a fake model that never stops calling tools.
from types import SimpleNamespace as NS
import agent

class Call:
    id = "c1"
    function = NS(name="lookup_order_status", arguments='{"order_id": "A100"}')
    def model_dump(self):
        return {"id": self.id, "type": "function",
                "function": {"name": self.function.name, "arguments": self.function.arguments}}

reply = NS(choices=[NS(message=NS(content=None, tool_calls=[Call()]))])
client = NS(chat=NS(completions=NS(create=lambda **kw: reply)))

answer, called = agent.triage(client, {"id": "TEST"})
assert len(called) == agent.MAX_ROUNDS and "human review" in answer
print("Safety cap OK")
