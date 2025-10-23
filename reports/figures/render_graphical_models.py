#!/usr/bin/env python3
"""
Render graphical models from DOT files to PNG format.
This script converts Graphviz .dot files to .png images for inclusion in LaTeX.
"""

import os
import subprocess
import sys

def render_dot_file(dot_file, output_file):
    """Render a .dot file to PNG using Graphviz."""
    try:
        # Try using dot command directly
        result = subprocess.run(
            ['dot', '-Tpng', dot_file, '-o', output_file],
            capture_output=True,
            text=True,
            check=True
        )
        print(f"✓ Successfully rendered {os.path.basename(dot_file)} -> {os.path.basename(output_file)}")
        return True
    except FileNotFoundError:
        print("Error: Graphviz 'dot' command not found.")
        print("Please install Graphviz from: https://graphviz.org/download/")
        return False
    except subprocess.CalledProcessError as e:
        print(f"Error rendering {dot_file}:")
        print(e.stderr)
        return False

def main():
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))

    # Define the DOT files and their output PNG files
    models = [
        ('q1_graphical_model.dot', 'q1_graphical_model.png'),
        ('q2_graphical_model.dot', 'q2_graphical_model.png'),
        ('bernoulli_mixture_model.dot', 'bernoulli_mixture_model.png'),
    ]

    success_count = 0
    for dot_file, png_file in models:
        dot_path = os.path.join(script_dir, dot_file)
        png_path = os.path.join(script_dir, png_file)

        if not os.path.exists(dot_path):
            print(f"Warning: {dot_file} not found, skipping...")
            continue

        if render_dot_file(dot_path, png_path):
            success_count += 1

    print(f"\nRendered {success_count}/{len(models)} graphical models successfully.")

    if success_count < len(models):
        print("\nAlternative: You can also use online Graphviz renderers:")
        print("  - https://dreampuf.github.io/GraphvizOnline/")
        print("  - http://www.webgraphviz.com/")
        sys.exit(1)

if __name__ == '__main__':
    main()
