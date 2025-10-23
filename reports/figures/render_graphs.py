#!/usr/bin/env python3
"""Render DOT files to PNG using the graphviz Python package."""

import os
import sys

try:
    import graphviz
except ImportError:
    print("Installing graphviz package...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "graphviz"])
    import graphviz

def render_dot_to_png(dot_file, output_file):
    """Render a DOT file to PNG."""
    # Read the DOT file
    with open(dot_file, 'r') as f:
        dot_source = f.read()

    # Create a Source object
    src = graphviz.Source(dot_source)

    # Render to PNG (removes .png extension as graphviz adds it)
    output_path = output_file.replace('.png', '')
    src.render(output_path, format='png', cleanup=True)

    print(f"✓ Rendered {os.path.basename(dot_file)} -> {os.path.basename(output_file)}")

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))

    files = [
        ('q1_graphical_model.dot', 'q1_graphical_model.png'),
        ('q2_graphical_model.dot', 'q2_graphical_model.png'),
        ('bernoulli_mixture_model.dot', 'bernoulli_mixture_model.png'),
    ]

    for dot_file, png_file in files:
        dot_path = os.path.join(script_dir, dot_file)
        png_path = os.path.join(script_dir, png_file)

        if os.path.exists(dot_path):
            try:
                render_dot_to_png(dot_path, png_path)
            except Exception as e:
                print(f"Error rendering {dot_file}: {e}")
        else:
            print(f"Warning: {dot_file} not found")

    print("\nDone!")

if __name__ == '__main__':
    main()
