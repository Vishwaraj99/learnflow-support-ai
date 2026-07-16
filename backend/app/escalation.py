ESCALATION_CATEGORIES = {
    "refund": [
        "refund",
        "money back",
        "return my money",
        "cancel payment"
    ],
    "billing": [
        "billing",
        "charged",
        "payment issue",
        "invoice",
        "double charge"
    ],
    "account_deletion": [
        "delete account",
        "remove account",
        "close account"
    ],
    "security": [
        "hack",
        "hacked",
        "security",
        "stolen",
        "breach",
        "password leaked"
    ],
    "abusive": [
        "stupid",
        "idiot",
        "worst",
        "useless",
        "angry",
        "terrible"
    ]
}


def check_escalation(message: str):

    text = message.lower()

    for category, keywords in ESCALATION_CATEGORIES.items():

        for keyword in keywords:

            if keyword in text:

                return {
                    "needs_human": True,
                    "category": category
                }

    return {
        "needs_human": False,
        "category": None
    }


def generate_summary(message: str, category: str):

    return (
        f"Customer message: '{message}'. "
        f"Escalation category: {category}. "
        f"This conversation requires a human support agent."
    )