# Python-Election-Votes
Console program in Python to record, aggregate, and rank election votes using dictionaries and tuple lists.

Features

CreationElections(elections): Prompts the user to enter candidates, voters, and their vote counts, storing them as (voter, votes) tuples inside a dictionary mapped by candidate name.

AfficherResultats(elections): Calculates and displays the total votes and list of voters for each candidate.

CandidatMaxVotes(elections): Finds and returns the candidate(s) with the highest total vote count (handles ties).

ElecteursDistincts(elections): Returns a list of all unique voters across every candidate.

AnnulerVote(elections, candidat, electeur): Removes all votes cast by a specific voter for a given candidate.

AjouterVote(elections, candidat, electeur, nb_votes): Adds a new vote entry for a candidate (creating the candidate key if it doesn't exist yet).

Data Structure

Votes are stored in a dictionary where each key is a candidate's name and its value is a list of (voter, vote_count) tuples:

{
    "Candidat A": [("Electeur 1", 3), ("Electeur 2", 1)],
    "Candidat B": [("Electeur 3", 5)]
}


How to Run

Make sure Python 3 is installed on your machine.

Open your terminal in the project folder and run:
