"""Generate a polite request for free Claude access."""


def build_request(name: str, reason: str) -> str:
	"""Return a concise, honest request to Anthropic."""
	return f"""Subject: Request for free Claude access

Hello Anthropic team,

My name is {name}. I am interested in using Claude for {reason}.
I currently cannot afford a paid plan and would be grateful if you could
consider offering free or educational access, if available.

Thank you for your time and consideration.

Best regards,

heheh
{name}
"""


if __name__ == "__main__":
	print(build_request("Your Name", "learning and personal projects"))
