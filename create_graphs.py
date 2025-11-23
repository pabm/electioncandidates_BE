#!/usr/bin/env python3
"""
Generate visualizations for Belgian election candidates data
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

# Create output directory for graphs
os.makedirs('graphs', exist_ok=True)

# Load data
print("Loading data...")
df = pd.read_csv('candidatelist.csv')
print(f"Loaded {len(df)} candidates")

# Display basic info
print("\nData overview:")
print(df.head())
print("\nColumns:", df.columns.tolist())
print("\nData shape:", df.shape)

# 1. Candidates by Election Year
print("\nCreating Graph 1: Candidates by Election Year...")
plt.figure(figsize=(12, 6))
year_counts = df['election_year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values, color='steelblue', edgecolor='black')
plt.xlabel('Election Year', fontsize=12, fontweight='bold')
plt.ylabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.title('Belgian Election Candidates by Year (2004-2019)', fontsize=14, fontweight='bold')
plt.xticks(year_counts.index)
plt.grid(axis='y', alpha=0.3)
for i, v in enumerate(year_counts.values):
    plt.text(year_counts.index[i], v + 500, str(v), ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig('graphs/1_candidates_by_year.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/1_candidates_by_year.png")
plt.close()

# 2. Candidates by Party Identification
print("\nCreating Graph 2: Candidates by Party Identification...")
plt.figure(figsize=(14, 6))
party_counts = df['party_identified'].value_counts()
# Filter out missing values and keep top parties
party_counts = party_counts[party_counts.index.notna()]
colors = sns.color_palette("husl", len(party_counts))
plt.bar(range(len(party_counts)), party_counts.values, color=colors, edgecolor='black')
plt.xlabel('Party Affiliation', fontsize=12, fontweight='bold')
plt.ylabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.title('Belgian Election Candidates by Party Affiliation', fontsize=14, fontweight='bold')
plt.xticks(range(len(party_counts)), party_counts.index, rotation=45, ha='right')
plt.grid(axis='y', alpha=0.3)
for i, v in enumerate(party_counts.values):
    plt.text(i, v + 200, str(v), ha='center', va='bottom', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig('graphs/2_candidates_by_party.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/2_candidates_by_party.png")
plt.close()

# 3. Candidates by Election Type
print("\nCreating Graph 3: Candidates by Election Type...")
plt.figure(figsize=(10, 6))
election_types = {
    'Federal': df['federal'].sum(),
    'Regional': df['regional'].sum(),
    'European': df['european'].sum(),
    'Municipal': df['municipal'].sum()
}
colors_election = ['#e74c3c', '#3498db', '#f39c12', '#2ecc71']
plt.bar(election_types.keys(), election_types.values(), color=colors_election, edgecolor='black')
plt.xlabel('Election Type', fontsize=12, fontweight='bold')
plt.ylabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.title('Belgian Election Candidates by Election Type', fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
for i, (k, v) in enumerate(election_types.items()):
    plt.text(i, v + 1000, str(v), ha='center', va='bottom', fontweight='bold')
plt.tight_layout()
plt.savefig('graphs/3_candidates_by_election_type.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/3_candidates_by_election_type.png")
plt.close()

# 4. Party Trends Over Time (for identified parties only)
print("\nCreating Graph 4: Party Trends Over Time...")
party_year = df[df['party_identified'].notna()].groupby(['election_year', 'party_identified']).size().unstack(fill_value=0)
plt.figure(figsize=(14, 7))
for party in party_year.columns:
    plt.plot(party_year.index, party_year[party], marker='o', linewidth=2, label=party)
plt.xlabel('Election Year', fontsize=12, fontweight='bold')
plt.ylabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.title('Party Affiliation Trends Over Time', fontsize=14, fontweight='bold')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
plt.grid(True, alpha=0.3)
plt.xticks(party_year.index)
plt.tight_layout()
plt.savefig('graphs/4_party_trends_over_time.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/4_party_trends_over_time.png")
plt.close()

# 5. Election Types Distribution by Year (Stacked Bar Chart)
print("\nCreating Graph 5: Election Types Distribution by Year...")
plt.figure(figsize=(14, 7))
election_by_year = df.groupby('election_year')[['federal', 'regional', 'european', 'municipal']].sum()
election_by_year.plot(kind='bar', stacked=True,
                      color=['#e74c3c', '#3498db', '#f39c12', '#2ecc71'],
                      edgecolor='black', width=0.7)
plt.xlabel('Election Year', fontsize=12, fontweight='bold')
plt.ylabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.title('Distribution of Election Types by Year', fontsize=14, fontweight='bold')
plt.legend(title='Election Type', labels=['Federal', 'Regional', 'European', 'Municipal'])
plt.xticks(rotation=0)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('graphs/5_election_types_by_year.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/5_election_types_by_year.png")
plt.close()

# 6. Top 10 Most Common List Names
print("\nCreating Graph 6: Top 10 Most Common List Names...")
plt.figure(figsize=(14, 6))
top_lists = df['list_name'].value_counts().head(10)
top_lists = top_lists[top_lists.index.notna()]
plt.barh(range(len(top_lists)), top_lists.values, color='coral', edgecolor='black')
plt.yticks(range(len(top_lists)), top_lists.index)
plt.xlabel('Number of Candidates', fontsize=12, fontweight='bold')
plt.ylabel('List Name', fontsize=12, fontweight='bold')
plt.title('Top 10 Most Common List Names', fontsize=14, fontweight='bold')
plt.grid(axis='x', alpha=0.3)
for i, v in enumerate(top_lists.values):
    plt.text(v + 50, i, str(v), va='center', fontweight='bold')
plt.tight_layout()
plt.savefig('graphs/6_top_list_names.png', dpi=300, bbox_inches='tight')
print("✓ Saved: graphs/6_top_list_names.png")
plt.close()

# Summary statistics
print("\n" + "="*60)
print("SUMMARY STATISTICS")
print("="*60)
print(f"Total candidates: {len(df):,}")
print(f"Election years covered: {df['election_year'].min()} - {df['election_year'].max()}")
print(f"\nCandidates by election type:")
print(f"  Federal: {df['federal'].sum():,}")
print(f"  Regional: {df['regional'].sum():,}")
print(f"  European: {df['european'].sum():,}")
print(f"  Municipal: {df['municipal'].sum():,}")
print(f"\nUnique parties identified: {df['party_identified'].nunique()}")
print(f"Candidates with party identification: {df['party_identified'].notna().sum():,}")
print(f"Candidates without party identification: {df['party_identified'].isna().sum():,}")
print("\n" + "="*60)
print("All graphs have been saved to the 'graphs/' directory!")
print("="*60)
