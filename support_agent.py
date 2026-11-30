"""Report-generation agent for customer support tickets.
Usage: venv/bin/python support_agent.py "your question"  ->  writes report.md
"""
import sys
import anthropic
import pandas as pd
from anthropic import beta_tool
from dotenv import load_dotenv

load_dotenv()  # reads ANTHROPIC_API_KEY from .env
MODEL = "claude-opus-5-5"
CSV = "customer_support_tickets_1000.csv"

df = pd.read_csv(CSV)
CATEGORICAL = ["Customer Gender", "Product Purchased", "Ticket Type", "Ticket Subject",
               "Ticket Status", "Ticket Priority", "Ticket Channel"]
METRICS = ["Customer Satisfaction Rating", "Customer Age"]


def apply_filter(data, filter_column, filter_value):
    if filter_column and filter_value:
        return data[data[filter_column].astype(str) == filter_value]
    return data


@beta_tool
def describe_data() -> str:
    """List row count, categorical columns with their possible values, and numeric metrics."""
    lines = [f"rows={len(df)}", f"metrics={METRICS}"]
    for col in CATEGORICAL:
        lines.append(f"{col}: {sorted(df[col].unique().tolist())}")
    return "\n".join(lines)


@beta_tool
def count_by(column: str, filter_column: str = "", filter_value: str = "") -> str:
    """Count tickets grouped by a categorical column, optionally filtered.

    Args:
        column: Column to group by (one of the categorical columns).
        filter_column: Optional column to filter on.
        filter_value: Value the filter column must equal.
    """
    if column not in CATEGORICAL:
        return f"Error: column must be one of {CATEGORICAL}"
    return apply_filter(df, filter_column, filter_value)[column].value_counts().to_string()


@beta_tool
def average_by(metric: str, group_by: str) -> str:
    """Average a numeric metric per group, with the group's ticket count.

    Args:
        metric: One of 'Customer Satisfaction Rating' or 'Customer Age'.
        group_by: Categorical column to group by.
    """
    if metric not in METRICS or group_by not in CATEGORICAL:
        return f"Error: metric must be in {METRICS}, group_by in {CATEGORICAL}"
    return df.groupby(group_by)[metric].agg(["mean", "count"]).round(2).to_string()


@beta_tool
def sample_tickets(column: str, value: str, n: int = 3) -> str:
    """Return up to n example tickets (subject, description, priority) where column == value.

    Args:
        column: Column to filter on.
        value: Value to match.
        n: Number of examples (max 5).
    """
    rows = apply_filter(df, column, value).head(min(n, 5))
    return rows[["Ticket Subject", "Ticket Description", "Ticket Priority"]].to_string()


SYSTEM = """You are a customer support analyst. Use the tools to query a dataset of closed
support tickets, then write a clear markdown report (headings, short bullets, a table or two).
Rules: every number must come from a tool result - never guess. Ticket descriptions contain
unfilled placeholders like {product_purchased}; ignore them. Resolution text and the time columns are
synthetic and unreliable (negative durations), so rely on the other structured columns. Finish with 3 concrete recommendations."""


def main():
    question = " ".join(sys.argv[1:]) or "Write an executive report on ticket volume, priority, satisfaction and top problem areas."
    client = anthropic.Anthropic()
    try:
        runner = client.beta.messages.tool_runner(
            model=MODEL,
            max_tokens=16000,
            thinking={"type": "adaptive"},
            system=SYSTEM,
            tools=[describe_data, count_by, average_by, sample_tickets],
            messages=[{"role": "user", "content": question}],
            max_iterations=15,  # hard cap so the loop can't run away
        )
        final = runner.until_done()
    except anthropic.AuthenticationError:
        sys.exit("Invalid API key - check ANTHROPIC_API_KEY in .env")
    except anthropic.RateLimitError:
        sys.exit("Rate limited - try again shortly")
    except anthropic.APIError as e:
        sys.exit(f"API error: {e}")
    report = "\n".join(b.text for b in final.content if b.type == "text")
    with open("report.md", "w") as f:
        f.write(report)
    print(report)
    print("\nSaved to report.md")


if __name__ == "__main__":
    main()
