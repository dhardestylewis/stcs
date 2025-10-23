"""Run Bernoulli mixture analysis on senate voting data for Question 3.1 Track C."""

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from probml_hw.bernoulli_mixture import (
    BernoulliMixtureConfig,
    BlockedBernoulliGibbs,
    CollapsedBernoulliGibbs,
)
from probml_hw.senate_data import create_senate_dataset


def plot_voting_patterns(votes, senators_df, bill_descriptions, output_dir):
    """Visualize the voting data."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Plot 1: Voting matrix
    im = axes[0].imshow(votes, aspect='auto', cmap='RdBu_r', vmin=0, vmax=1)
    axes[0].set_xlabel('Bill Number')
    axes[0].set_ylabel('Senator Index')
    axes[0].set_title('Senate Voting Patterns\n(Blue=No, Red=Yes)')
    plt.colorbar(im, ax=axes[0])

    # Plot 2: Party-wise voting averages
    parties = senators_df['party'].unique()
    party_avg_votes = []
    party_labels = []

    for party in sorted(parties):
        mask = senators_df['party'] == party
        if mask.sum() > 0:
            avg_votes = votes[mask].mean(axis=0)
            party_avg_votes.append(avg_votes)
            party_labels.append(f"{party} ({mask.sum()})")

    for i, (avg_votes, label) in enumerate(zip(party_avg_votes, party_labels)):
        axes[1].plot(avg_votes, marker='o', label=label, alpha=0.7)

    axes[1].set_xlabel('Bill Number')
    axes[1].set_ylabel('Average "Yes" Vote Proportion')
    axes[1].set_title('Average Voting by Party')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    axes[1].set_ylim([-0.05, 1.05])

    plt.tight_layout()
    plt.savefig(output_dir / 'voting_data.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'voting_data.png'}")


def plot_cluster_assignments(
    votes,
    senators_df,
    blocked_assignments,
    collapsed_assignments,
    output_dir
):
    """Plot cluster assignments from both samplers."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Blocked sampler - last iteration
    last_blocked = blocked_assignments[-1]
    sorted_idx_blocked = np.argsort(last_blocked)

    axes[0, 0].imshow(
        votes[sorted_idx_blocked],
        aspect='auto',
        cmap='RdBu_r',
        vmin=0,
        vmax=1
    )
    axes[0, 0].set_title('Blocked Sampler: Votes Sorted by Cluster')
    axes[0, 0].set_xlabel('Bill Number')
    axes[0, 0].set_ylabel('Senator (sorted)')

    # Collapsed sampler - last iteration
    last_collapsed = collapsed_assignments[-1]
    sorted_idx_collapsed = np.argsort(last_collapsed)

    axes[0, 1].imshow(
        votes[sorted_idx_collapsed],
        aspect='auto',
        cmap='RdBu_r',
        vmin=0,
        vmax=1
    )
    axes[0, 1].set_title('Collapsed Sampler: Votes Sorted by Cluster')
    axes[0, 1].set_xlabel('Bill Number')
    axes[0, 1].set_ylabel('Senator (sorted)')

    # Cluster size traces - blocked
    K = blocked_assignments.max() + 1
    for k in range(K):
        cluster_sizes = (blocked_assignments == k).sum(axis=1)
        axes[1, 0].plot(cluster_sizes, label=f'Cluster {k}', alpha=0.7)

    axes[1, 0].set_xlabel('Iteration (post burn-in)')
    axes[1, 0].set_ylabel('Cluster Size')
    axes[1, 0].set_title('Blocked Sampler: Cluster Sizes Over Time')
    axes[1, 0].legend()
    axes[1, 0].grid(True, alpha=0.3)

    # Cluster size traces - collapsed
    K = collapsed_assignments.max() + 1
    for k in range(K):
        cluster_sizes = (collapsed_assignments == k).sum(axis=1)
        axes[1, 1].plot(cluster_sizes, label=f'Cluster {k}', alpha=0.7)

    axes[1, 1].set_xlabel('Iteration (post burn-in)')
    axes[1, 1].set_ylabel('Cluster Size')
    axes[1, 1].set_title('Collapsed Sampler: Cluster Sizes Over Time')
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(output_dir / 'cluster_assignments.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'cluster_assignments.png'}")


def plot_learned_parameters(blocked_results, votes, senators_df, output_dir):
    """Plot learned parameters from blocked sampler."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Weight traces
    weights = blocked_results['weights']
    K = weights.shape[1]

    for k in range(K):
        axes[0, 0].plot(weights[:, k], label=f'Component {k}', alpha=0.7)

    axes[0, 0].set_xlabel('Iteration (post burn-in)')
    axes[0, 0].set_ylabel('Mixture Weight')
    axes[0, 0].set_title('Mixture Weight Traces')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # Final weights
    final_weights = weights[-100:].mean(axis=0)
    axes[0, 1].bar(range(K), final_weights)
    axes[0, 1].set_xlabel('Component')
    axes[0, 1].set_ylabel('Average Weight (last 100 iter)')
    axes[0, 1].set_title('Posterior Mean Mixture Weights')
    axes[0, 1].grid(True, alpha=0.3, axis='y')

    # Success probabilities heatmap (posterior mean)
    probs = blocked_results['probs']
    mean_probs = probs[-100:].mean(axis=0)  # Average last 100 iterations

    im = axes[1, 0].imshow(mean_probs, aspect='auto', cmap='RdBu_r', vmin=0, vmax=1)
    axes[1, 0].set_xlabel('Bill Number')
    axes[1, 0].set_ylabel('Component')
    axes[1, 0].set_title('Posterior Mean Success Probabilities\n(Red=likely Yes, Blue=likely No)')
    plt.colorbar(im, ax=axes[1, 0])

    # Compare learned clusters to actual parties
    final_assignments = blocked_results['assignments'][-1]
    party_cluster_counts = {}

    for party in senators_df['party'].unique():
        party_mask = senators_df['party'] == party
        party_cluster_counts[party] = [
            (final_assignments[party_mask] == k).sum()
            for k in range(K)
        ]

    x = np.arange(K)
    width = 0.25
    parties = sorted(party_cluster_counts.keys())

    for i, party in enumerate(parties):
        axes[1, 1].bar(
            x + i * width,
            party_cluster_counts[party],
            width,
            label=party
        )

    axes[1, 1].set_xlabel('Learned Cluster')
    axes[1, 1].set_ylabel('Number of Senators')
    axes[1, 1].set_title('Party Composition of Learned Clusters')
    axes[1, 1].set_xticks(x + width)
    axes[1, 1].set_xticklabels([f'C{k}' for k in range(K)])
    axes[1, 1].legend()
    axes[1, 1].grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig(output_dir / 'learned_parameters.png', dpi=150, bbox_inches='tight')
    plt.close()
    print(f"Saved: {output_dir / 'learned_parameters.png'}")


def main():
    """Run the Bernoulli mixture analysis."""
    # Setup
    project_root = Path(__file__).parent.parent
    senators_file = project_root / "senators.txt"
    output_dir = project_root / "reports" / "figures"
    output_dir.mkdir(parents=True, exist_ok=True)

    print("=" * 60)
    print("Question 3.1 Track C: Bernoulli Mixture for Senate Voting")
    print("=" * 60)
    print()

    # Generate synthetic voting data
    print("Loading senators and generating synthetic voting data...")
    votes, senators_df, bill_descriptions = create_senate_dataset(
        senators_file,
        num_bills=20,
        noise_level=0.15,
        seed=42
    )

    print(f"  Senators: {len(senators_df)}")
    print(f"  Bills: {len(bill_descriptions)}")
    print(f"  Party distribution:")
    for party, count in senators_df['party'].value_counts().items():
        print(f"    {party}: {count}")
    print()

    # Visualize raw voting data
    print("Creating voting data visualization...")
    plot_voting_patterns(votes, senators_df, bill_descriptions, output_dir)
    print()

    # Configure mixture model
    K = 3  # Expect 3 clusters (roughly Democrat, Republican, Independent/Moderate)
    config = BernoulliMixtureConfig(
        num_components=K,
        num_features=votes.shape[1],
        alpha_prior=np.ones(K),  # Uniform Dirichlet prior
        beta_prior_a=1.0,
        beta_prior_b=1.0,
        random_seed=42
    )

    # Run blocked Gibbs sampler
    print(f"Running blocked Gibbs sampler (K={K})...")
    blocked_sampler = BlockedBernoulliGibbs(config)
    blocked_results = blocked_sampler.run(
        votes,
        num_iters=1000,
        burn_in=200,
        rng=np.random.default_rng(42)
    )
    print(f"  Completed: {len(blocked_results['assignments'])} post-burnin samples")
    print()

    # Run collapsed Gibbs sampler
    print(f"Running collapsed Gibbs sampler (K={K})...")
    collapsed_sampler = CollapsedBernoulliGibbs(config)
    collapsed_results = collapsed_sampler.run(
        votes,
        num_iters=1000,
        burn_in=200,
        rng=np.random.default_rng(42)
    )
    print(f"  Completed: {len(collapsed_results['assignments'])} post-burnin samples")
    print()

    # Generate visualizations
    print("Creating cluster assignment visualizations...")
    plot_cluster_assignments(
        votes,
        senators_df,
        blocked_results['assignments'],
        collapsed_results['assignments'],
        output_dir
    )
    print()

    print("Creating learned parameters visualizations...")
    plot_learned_parameters(blocked_results, votes, senators_df, output_dir)
    print()

    # Summary statistics
    print("=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)
    print()

    final_weights = blocked_results['weights'][-100:].mean(axis=0)
    print("Posterior mean mixture weights (last 100 iterations):")
    for k in range(K):
        print(f"  Component {k}: {final_weights[k]:.3f}")
    print()

    final_assignments = blocked_results['assignments'][-1]
    print("Final cluster sizes (blocked sampler):")
    for k in range(K):
        count = (final_assignments == k).sum()
        print(f"  Cluster {k}: {count} senators ({100*count/len(votes):.1f}%)")
    print()

    print("Cluster purity (party composition):")
    for k in range(K):
        cluster_mask = final_assignments == k
        if cluster_mask.sum() > 0:
            print(f"  Cluster {k}:")
            cluster_senators = senators_df[cluster_mask]
            for party, count in cluster_senators['party'].value_counts().items():
                pct = 100 * count / cluster_mask.sum()
                print(f"    {party}: {count} ({pct:.1f}%)")
    print()

    print("All visualizations saved to:", output_dir)
    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
