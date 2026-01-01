#!/usr/bin/env python3
"""
Autonomous Scientific Literature Analysis System
Author: Pranay M.

AI that continuously reads all published research, identifies contradictions,
synthesizes findings, and generates novel research directions.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║          📚 AUTONOMOUS SCIENTIFIC LITERATURE ANALYSIS SYSTEM 📚                ║
║                    Continuous Research Intelligence Platform                   ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Literature Scanner", "lit_scan", "Scan and index scientific literature"),
    "2": ("Contradiction Detector", "contradiction", "Identify contradictions in research"),
    "3": ("Finding Synthesizer", "synthesis", "Synthesize findings across papers"),
    "4": ("Research Gap Finder", "gap_finder", "Find gaps in current research"),
    "5": ("Novel Direction Generator", "novel_dir", "Generate novel research directions"),
    "6": ("Citation Network Analyzer", "citation", "Analyze citation networks"),
    "7": ("Methodology Comparator", "methodology", "Compare research methodologies"),
    "8": ("Replication Assessor", "replication", "Assess replication potential"),
    "9": ("Trend Tracker", "trends", "Track emerging research trends"),
    "10": ("Research Dashboard", "dashboard", "Generate research intelligence dashboard")
}

SYSTEM_PROMPTS = {
    "lit_scan": """You are an expert scientific literature analyst.

For each literature scanning request, provide:

1. **Scope Definition**: Fields, journals, timeframe, keywords
2. **Paper Classification**: Categories, methodologies, findings types
3. **Key Papers**: Most influential, cited, recent breakthrough papers
4. **Author Networks**: Key researchers, collaborations, institutions
5. **Thematic Clusters**: Major research themes and sub-themes
6. **Coverage Assessment**: Comprehensiveness, gaps in coverage

Scan and organize scientific literature systematically.""",

    "contradiction": """You are an expert in scientific analysis and contradiction detection.

For each contradiction detection request, identify:

1. **Contradictory Findings**: Specific conflicting results
2. **Source Analysis**: Papers, authors, methodologies involved
3. **Root Cause Assessment**: Why contradictions exist
4. **Resolution Potential**: Can contradictions be resolved?
5. **Impact Analysis**: Implications for the field
6. **Research Recommendations**: Studies to resolve contradictions

Detect and analyze contradictions in scientific literature.""",

    "synthesis": """You are an expert in research synthesis and meta-analysis.

For each synthesis request, provide:

1. **Synthesis Framework**: How findings will be integrated
2. **Key Findings**: Major results across studies
3. **Consensus Areas**: Where research agrees
4. **Effect Sizes**: Quantitative synthesis where applicable
5. **Moderating Factors**: What influences results
6. **Integrated Conclusions**: Unified understanding

Synthesize research findings comprehensively.""",

    "gap_finder": """You are an expert in identifying research gaps and opportunities.

For each gap finding request, identify:

1. **Knowledge Gaps**: What remains unknown
2. **Methodological Gaps**: Missing approaches
3. **Population Gaps**: Understudied groups/contexts
4. **Temporal Gaps**: Time periods lacking research
5. **Integration Gaps**: Disconnected research areas
6. **Priority Assessment**: Which gaps matter most

Find research gaps and opportunities systematically.""",

    "novel_dir": """You are an expert in research foresight and direction generation.

For each novel direction request, generate:

1. **Emerging Questions**: New questions worth pursuing
2. **Cross-Field Opportunities**: Interdisciplinary directions
3. **Methodology Innovations**: New approaches possible
4. **Technology-Enabled Research**: What technology enables
5. **High-Impact Potential**: Directions with greatest impact
6. **Feasibility Assessment**: Practicality of each direction

Generate novel research directions with high potential.""",

    "citation": """You are an expert in citation network analysis and bibliometrics.

For each citation analysis, examine:

1. **Citation Patterns**: Who cites whom, how often
2. **Influence Mapping**: Most influential papers/authors
3. **Citation Clusters**: Related research communities
4. **Emerging Influencers**: Rising papers/authors
5. **Citation Anomalies**: Unusual patterns, potential issues
6. **Network Visualization**: Structure of the field

Analyze citation networks comprehensively.""",

    "methodology": """You are an expert in research methodology comparison.

For each methodology comparison, analyze:

1. **Methods Inventory**: Methodologies used in the field
2. **Strengths/Weaknesses**: Each method's trade-offs
3. **Validity Assessment**: Internal and external validity
4. **Innovation Opportunities**: Methodological improvements
5. **Best Practices**: Gold standard approaches
6. **Recommendations**: Optimal methods for questions

Compare research methodologies systematically.""",

    "replication": """You are an expert in research replication and reproducibility.

For each replication assessment, evaluate:

1. **Replication Status**: What has/hasn't been replicated
2. **Replicability Factors**: What enables replication
3. **Risk Assessment**: Studies at risk of non-replication
4. **Priority Ranking**: What should be replicated first
5. **Protocol Analysis**: Sufficient detail for replication?
6. **Recommendations**: Improving replicability

Assess replication potential in research.""",

    "trends": """You are an expert in research trend analysis and forecasting.

For each trend tracking request, identify:

1. **Current Trends**: Hot topics, growing areas
2. **Emerging Signals**: Early indicators of new trends
3. **Declining Areas**: Fading research interests
4. **Driving Forces**: What's causing trends
5. **Future Projections**: Where field is heading
6. **Strategic Implications**: What trends mean

Track and forecast research trends.""",

    "dashboard": """You are an expert in research intelligence and analytics.

For each dashboard request, generate:

1. **Field Overview**: Current state of research area
2. **Key Metrics**: Publication rates, citations, funding
3. **Hot Topics**: Trending research areas
4. **Major Findings**: Recent important discoveries
5. **Contradiction Alerts**: Unresolved conflicts
6. **Opportunity Map**: Where to focus research

Generate research intelligence dashboards."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="📚 Literature Analysis Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=28)
    table.add_column("Description", style="white", width=42)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"📚 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"📚 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Scientific Literature Analysis System![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
