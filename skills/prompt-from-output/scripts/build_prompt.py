#!/usr/bin/env python3
"""Build a structured prompt draft from desired-output inputs."""

from __future__ import annotations

import argparse
import textwrap


def split_items(value: str | None) -> list[str]:
    if not value:
        return []
    raw_items = []
    for chunk in value.replace(";", "\n").splitlines():
        chunk = chunk.strip(" -\t")
        if chunk:
            raw_items.append(chunk)
    return raw_items


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a prompt draft from a desired output.")
    parser.add_argument("--desired-output", required=True, help="The artifact or outcome the user wants.")
    parser.add_argument("--audience", help="Intended audience or user of the output.")
    parser.add_argument("--tone", help="Desired tone or voice.")
    parser.add_argument("--format", dest="output_format", help="Required output structure or format.")
    parser.add_argument("--context", help="Source context the model should use.")
    parser.add_argument("--constraints", help="Semicolon- or newline-separated requirements and exclusions.")
    parser.add_argument("--examples", help="Examples or style samples to imitate.")
    parser.add_argument("--quality", help="Acceptance criteria or final checks.")
    args = parser.parse_args()

    requirements = split_items(args.constraints)
    if args.audience:
        requirements.append(f"Write for this audience: {args.audience}.")
    if args.tone:
        requirements.append(f"Use this tone: {args.tone}.")

    requirement_block = "\n".join(f"- {item}" for item in requirements) or "- Preserve accuracy and do not invent missing facts."

    sections = [
        "You are an expert assistant that produces precise, useful outputs.",
        "",
        "Context:",
        args.context or "{Add the source material or background here.}",
        "",
        "Task:",
        f"Create {args.desired_output}.",
        "",
        "Requirements:",
        requirement_block,
        "",
        "Output format:",
        args.output_format or "{Specify sections, schema, length, and any formatting rules.}",
    ]

    if args.examples:
        sections.extend(["", "Examples or style sample:", args.examples])

    sections.extend(
        [
            "",
            "Quality bar:",
            args.quality
            or "Before finalizing, check that the output matches the requested format, satisfies every requirement, and clearly handles missing information.",
        ]
    )

    print(textwrap.dedent("\n".join(sections)).strip())


if __name__ == "__main__":
    main()
