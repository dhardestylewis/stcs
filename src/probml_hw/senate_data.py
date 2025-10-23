"""Generate synthetic senate voting data based on real senator names and parties."""

from __future__ import annotations

from pathlib import Path
from typing import Tuple

import numpy as np
import pandas as pd


def load_senators(senators_file: str | Path) -> pd.DataFrame:
    """Load senator names and extract party affiliation.

    Args:
        senators_file: Path to senators.txt file

    Returns:
        DataFrame with columns: name, party, state
    """
    senators = []
    with open(senators_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            # Parse "LastName (Party-State)"
            if '(' in line and ')' in line:
                name_part = line[:line.index('(')].strip()
                info_part = line[line.index('(')+1:line.index(')')].strip()

                # Split "Party-State"
                if '-' in info_part:
                    party, state = info_part.split('-', 1)
                    senators.append({
                        'name': name_part,
                        'party': party.strip(),
                        'state': state.strip()
                    })

    return pd.DataFrame(senators)


def generate_synthetic_votes(
    senators_df: pd.DataFrame,
    num_bills: int = 20,
    party_voting_patterns: dict | None = None,
    noise_level: float = 0.15,
    seed: int = 42
) -> Tuple[np.ndarray, pd.DataFrame, list]:
    """Generate synthetic voting data with party-based patterns.

    Args:
        senators_df: DataFrame with senator information
        num_bills: Number of bills to simulate
        party_voting_patterns: Dict mapping party to base voting probability for each bill
        noise_level: Amount of random variation in voting
        seed: Random seed for reproducibility

    Returns:
        votes: Binary array of shape (num_senators, num_bills)
        senators_df: Input DataFrame (unchanged)
        bill_descriptions: List of bill descriptions
    """
    rng = np.random.default_rng(seed)
    num_senators = len(senators_df)

    # Default voting patterns if not provided
    if party_voting_patterns is None:
        # Create 3 clusters of bills:
        # - Liberal bills (Democrats likely yes, Republicans likely no)
        # - Conservative bills (Republicans likely yes, Democrats likely no)
        # - Bipartisan bills (both parties split)

        party_probs = {
            'D': [],  # Democrats
            'R': [],  # Republicans
            'I': []   # Independents
        }

        bill_types = []
        for i in range(num_bills):
            if i < num_bills // 3:
                # Liberal bills
                party_probs['D'].append(0.85)
                party_probs['R'].append(0.15)
                party_probs['I'].append(0.70)
                bill_types.append('Liberal')
            elif i < 2 * num_bills // 3:
                # Conservative bills
                party_probs['D'].append(0.15)
                party_probs['R'].append(0.85)
                party_probs['I'].append(0.50)
                bill_types.append('Conservative')
            else:
                # Bipartisan bills
                party_probs['D'].append(0.60)
                party_probs['R'].append(0.55)
                party_probs['I'].append(0.58)
                bill_types.append('Bipartisan')

        party_voting_patterns = party_probs

    # Generate bill descriptions
    bill_descriptions = []
    for i in range(num_bills):
        bill_type = bill_types[i] if i < len(bill_types) else 'General'
        bill_descriptions.append(f"Bill {i+1:02d} ({bill_type})")

    # Generate votes based on party
    votes = np.zeros((num_senators, num_bills), dtype=int)

    for i, row in senators_df.iterrows():
        party = row['party']

        for j in range(num_bills):
            # Base probability from party pattern
            if party in party_voting_patterns:
                base_prob = party_voting_patterns[party][j]
            else:
                base_prob = 0.5  # Unknown parties vote randomly

            # Add individual senator noise
            prob = np.clip(base_prob + rng.normal(0, noise_level), 0, 1)

            # Sample vote
            votes[i, j] = rng.binomial(1, prob)

    return votes, senators_df, bill_descriptions


def create_senate_dataset(
    senators_file: str | Path,
    num_bills: int = 20,
    noise_level: float = 0.15,
    seed: int = 42
) -> Tuple[np.ndarray, pd.DataFrame, list]:
    """Create complete synthetic senate voting dataset.

    Args:
        senators_file: Path to senators.txt file
        num_bills: Number of bills to simulate
        noise_level: Amount of random variation
        seed: Random seed

    Returns:
        votes: Binary voting matrix (senators × bills)
        senators_df: DataFrame with senator metadata
        bill_descriptions: List of bill descriptions
    """
    senators_df = load_senators(senators_file)
    votes, senators_df, bill_descriptions = generate_synthetic_votes(
        senators_df,
        num_bills=num_bills,
        noise_level=noise_level,
        seed=seed
    )

    return votes, senators_df, bill_descriptions


if __name__ == "__main__":
    # Test the data generation
    senators_file = Path(__file__).parent.parent.parent / "senators.txt"

    if senators_file.exists():
        votes, senators_df, bills = create_senate_dataset(
            senators_file,
            num_bills=20
        )

        print(f"Generated voting data:")
        print(f"  Senators: {len(senators_df)}")
        print(f"  Bills: {len(bills)}")
        print(f"  Votes shape: {votes.shape}")
        print(f"\nParty distribution:")
        print(senators_df['party'].value_counts())
        print(f"\nSample votes (first 5 senators, first 10 bills):")
        print(votes[:5, :10])
    else:
        print(f"Error: {senators_file} not found")
