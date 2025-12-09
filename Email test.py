# Import required modules
import requests  # For making HTTP requests to APIs
import json      # For handling JSON data
def fetch_epl_table():
    """
    Filters and returns the top 5 selected teams from the provided full_table.
    """
    # Teams to filter and display
    target_teams = ["Manchester United", "Chelsea", "Arsenal", "Manchester City", "Liverpool"]
    # Use the provided full_table directly
    full_table = [
        {"Team": "Abhishek (Arsenal)", "Played": "2", "Won": "2", "Drawn": "0", "Lost": "0", "GF": "6", "GA": "0", "GD": "6", "Points": "6", "Position": 1},
        {"Team": "Tottenham Hotspur", "Played": "2", "Won": "2", "Drawn": "0", "Lost": "0", "GF": "5", "GA": "0", "GD": "5", "Points": "6", "Position": 2},
        {"Team": "Meekey (Liverpool)", "Played": "2", "Won": "2", "Drawn": "0", "Lost": "0", "GF": "7", "GA": "4", "GD": "3", "Points": "6", "Position": 3},
        {"Team": "Devas (Chelsea)", "Played": "2", "Won": "1", "Drawn": "1", "Lost": "0", "GF": "5", "GA": "1", "GD": "4", "Points": "4", "Position": 4},
        {"Team": "Nottingham Forest", "Played": "2", "Won": "1", "Drawn": "1", "Lost": "0", "GF": "4", "GA": "2", "GD": "2", "Points": "4", "Position": 5},
        {"Team": "Bikash (Manchester City)", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "4", "GA": "2", "GD": "2", "Points": "3", "Position": 6},
        {"Team": "Sunderland AFC", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "3", "GA": "2", "GD": "1", "Points": "3", "Position": 7},
        {"Team": "Everton FC", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "2", "GA": "1", "GD": "1", "Points": "3", "Position": 8},
        {"Team": "AFC Bournemouth", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "3", "GA": "4", "GD": "-1", "Points": "3", "Position": 9},
        {"Team": "Brentford FC", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "2", "GA": "3", "GD": "-1", "Points": "3", "Position": 10},
        {"Team": "Burnley FC", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "2", "GA": "3", "GD": "-1", "Points": "3", "Position": 11},
        {"Team": "Leeds United", "Played": "2", "Won": "1", "Drawn": "0", "Lost": "1", "GF": "1", "GA": "5", "GD": "-4", "Points": "3", "Position": 12},
        {"Team": "Fulham FC", "Played": "2", "Won": "0", "Drawn": "2", "Lost": "0", "GF": "2", "GA": "2", "GD": "0", "Points": "2", "Position": 13},
        {"Team": "Crystal Palace", "Played": "2", "Won": "0", "Drawn": "2", "Lost": "0", "GF": "1", "GA": "1", "GD": "0", "Points": "2", "Position": 14},
        {"Team": "Newcastle United", "Played": "2", "Won": "0", "Drawn": "1", "Lost": "1", "GF": "2", "GA": "3", "GD": "-1", "Points": "1", "Position": 15},
        {"Team": "Prashant (Manchester United)", "Played": "2", "Won": "0", "Drawn": "1", "Lost": "1", "GF": "1", "GA": "2", "GD": "-1", "Points": "1", "Position": 16},
        {"Team": "Aston Villa", "Played": "2", "Won": "0", "Drawn": "1", "Lost": "1", "GF": "0", "GA": "1", "GD": "-1", "Points": "1", "Position": 17},
        {"Team": "Brighton & Hove Albion", "Played": "2", "Won": "0", "Drawn": "1", "Lost": "1", "GF": "1", "GA": "3", "GD": "-2", "Points": "1", "Position": 18},
        {"Team": "Wolverhampton Wanderers", "Played": "2", "Won": "0", "Drawn": "0", "Lost": "2", "GF": "0", "GA": "5", "GD": "-5", "Points": "0", "Position": 19},
        {"Team": "West Ham United", "Played": "2", "Won": "0", "Drawn": "0", "Lost": "2", "GF": "1", "GA": "8", "GD": "-7", "Points": "0", "Position": 20},
    ]
    filtered_data = []
    for entry in full_table:
        team_name = entry.get("Team", "")
        for target in target_teams:
            if target.lower() in team_name.lower() or team_name.lower() in target.lower():
                filtered_data.append(entry)
                break
    filtered_data.sort(key=lambda x: int(x.get("Points", 0)), reverse=True)
    for i, team in enumerate(filtered_data):
        team["Position"] = i + 1
    return filtered_data[:5]
def fetch_from_fpl_api():
    """
    Fetches EPL standings from Fantasy Premier League API (no key required).
    Returns a list of team dictionaries.
    """
    url = "https://fantasy.premierleague.com/api/bootstrap-static/"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            teams = data.get("teams", [])
            table_data = []
            for team in teams:
                table_data.append({
                    "Team": team.get("name", ""),
                    "Played": str(team.get("played", 0)),
                    "Won": str(team.get("win", 0)),
                    "Drawn": str(team.get("draw", 0)),
                    "Lost": str(team.get("loss", 0)),
                    "GF": str(team.get("goals_scored", 0)),
                    "GA": str(team.get("goals_conceded", 0)),
                    "GD": str(team.get("goals_scored", 0) - team.get("goals_conceded", 0)),
                    "Points": str(team.get("points", 0)),
                    "Position": team.get("position", 0)
                })
            if table_data:
                return table_data
    except Exception as e:
        print("FPL API error:", e)
    return None

def fetch_from_football_data_api(api_key):
    """
    Fetches EPL standings from Football-Data.org API (requires API key).
    Returns a list of team dictionaries.
    """
    url = "https://api.football-data.org/v4/competitions/PL/standings"
    headers = {"X-Auth-Token": api_key}
    try:
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            data = response.json()
            standings = data.get("standings", [])
            if standings:
                table = standings[0].get("table", [])
                table_data = []
                for entry in table:
                    team = entry.get("team", {})
                    table_data.append({
                        "Team": team.get("name", ""),
                        "Played": str(entry.get("playedGames", 0)),
                        "Won": str(entry.get("won", 0)),
                        "Drawn": str(entry.get("draw", 0)),
                        "Lost": str(entry.get("lost", 0)),
                        "GF": str(entry.get("goalsFor", 0)),
                        "GA": str(entry.get("goalsAgainst", 0)),
                        "GD": str(entry.get("goalDifference", 0)),
                        "Points": str(entry.get("points", 0)),
                        "Position": entry.get("position", 0)
                    })
                if table_data:
                    return table_data
    except Exception as e:
        print("Football-Data.org API error:", e)
    return None

def fetch_from_free_api():
    """
    Attempts to fetch EPL standings from ESPN's public API.
    Parses the JSON response and extracts team stats.
    Returns a list of team dictionaries, or raises an exception if unsuccessful.
    """
    urls_to_try = [
        "https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/standings"
    ]

    # Set headers to mimic a browser request
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json"
    }

    for url in urls_to_try:
        try:
            response = requests.get(url, headers=headers, timeout=5)
            if response.status_code == 200:
                data = response.json()

                # Check if the expected data structure is present
                if "children" in data:
                    table_data = []
                    for entry in data.get("children", []):
                        standings = entry.get("standings", {}).get("entries", [])
                        for team_entry in standings:
                            team = team_entry.get("team", {})
                            stats = team_entry.get("stats", [])

                            if team.get("name"):
                                # Extract relevant stats
                                points = next((s["value"] for s in stats if s.get("name") == "points"), 0)
                                played = next((s["value"] for s in stats if s.get("name") == "gamesPlayed"), 0)
                                wins = next((s["value"] for s in stats if s.get("name") == "wins"), 0)
                                draws = next((s["value"] for s in stats if s.get("name") == "ties"), 0)
                                losses = next((s["value"] for s in stats if s.get("name") == "losses"), 0)
                                gf = next((s["value"] for s in stats if s.get("name") == "pointsFor"), 0)
                                ga = next((s["value"] for s in stats if s.get("name") == "pointsAgainst"), 0)

                                # Build team dictionary
                                table_data.append({
                                    "Team": team["name"],
                                    "Played": str(played),
                                    "Won": str(wins),
                                    "Drawn": str(draws),
                                    "Lost": str(losses),
                                    "GF": str(gf),
                                    "GA": str(ga),
                                    "GD": str(gf - ga),
                                    "Points": str(points),
                                    "Position": len(table_data) + 1
                                })

                    # Return the table if data was found
                    if table_data:
                        return table_data
        except Exception:
            # If an error occurs, try the next URL
            continue

    # If all URLs fail, raise an exception
    raise Exception("No API endpoints working")

def fetch_from_espn():
    """
    Placeholder for ESPN scraping (not implemented).
    Always raises an exception.
    """
    raise Exception("ESPN scraping not available")

def fetch_from_bbc():
    """
    Placeholder for BBC scraping (not implemented).
    Always raises an exception.
    """
    raise Exception("BBC scraping not available")

def fetch_from_skysports():
    """
    Placeholder for Sky Sports scraping (not implemented).
    Always raises an exception.
    """
    raise Exception("Sky Sports scraping not available")

def fetch_from_rapidapi():
    """
    Fetches the EPL table from RapidAPI's Heisenbug Premier League Live Scores API.
    Returns the data as a list of dictionaries, or raises an exception if unsuccessful.
    """
    url = "https://heisenbug-premier-league-live-scores-v1.p.rapidapi.com/api/premierleague/table"
    headers = {
        "x-rapidapi-host": "heisenbug-premier-league-live-scores-v1.p.rapidapi.com",
        "x-rapidapi-key": "YOUR_RAPIDAPI_KEY"  # Replace with your actual RapidAPI key
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        # Parse and return the table data as needed
        return data
    else:
        print("Error:", response.status_code, response.text)
        return None

def get_sample_data():
    """
    Returns a hardcoded sample EPL table for the 2024-25 season.
    Used as a fallback if live data cannot be fetched.
    Only returns the selected target teams.
    """
    # Full league table with actual positions for 2024-25 season early standings
    # Latest EPL table sample data as of August 25, 2025
    full_table = [
[
  {"Team": "Liverpool FC", "Played": "3", "Won": "3", "Drawn": "0", "Lost": "0", "GF": "8", "GA": "4", "GD": "4", "Points": "9", "Position": 1},
  {"Team": "Chelsea FC", "Played": "3", "Won": "2", "Drawn": "1", "Lost": "0", "GF": "7", "GA": "1", "GD": "6", "Points": "7", "Position": 2},
  {"Team": "Arsenal FC", "Played": "3", "Won": "2", "Drawn": "0", "Lost": "1", "GF": "6", "GA": "1", "GD": "5", "Points": "6", "Position": 3},
  {"Team": "Tottenham Hotspur", "Played": "3", "Won": "2", "Drawn": "0", "Lost": "1", "GF": "5", "GA": "1", "GD": "4", "Points": "6", "Position": 4},
  {"Team": "Everton FC", "Played": "3", "Won": "2", "Drawn": "0", "Lost": "1", "GF": "5", "GA": "3", "GD": "2", "Points": "6", "Position": 5},
  {"Team": "Sunderland AFC", "Played": "3", "Won": "2", "Drawn": "0", "Lost": "1", "GF": "5", "GA": "3", "GD": "2", "Points": "6", "Position": 6},
  {"Team": "AFC Bournemouth", "Played": "3", "Won": "2", "Drawn": "0", "Lost": "1", "GF": "4", "GA": "4", "GD": "0", "Points": "6", "Position": 7},
  {"Team": "Crystal Palace", "Played": "3", "Won": "1", "Drawn": "2", "Lost": "0", "GF": "4", "GA": "1", "GD": "3", "Points": "5", "Position": 8},
  {"Team": "Manchester United", "Played": "3", "Won": "1", "Drawn": "1", "Lost": "1", "GF": "4", "GA": "4", "GD": "0", "Points": "4", "Position": 9},
  {"Team": "Nottingham Forest", "Played": "3", "Won": "1", "Drawn": "1", "Lost": "1", "GF": "4", "GA": "5", "GD": "-1", "Points": "4", "Position": 10},
  {"Team": "Brighton & Hove Albion", "Played": "3", "Won": "1", "Drawn": "1", "Lost": "1", "GF": "3", "GA": "4", "GD": "-1", "Points": "4", "Position": 11},
  {"Team": "Leeds United", "Played": "3", "Won": "1", "Drawn": "1", "Lost": "1", "GF": "1", "GA": "5", "GD": "-4", "Points": "4", "Position": 12},
  {"Team": "Manchester City", "Played": "3", "Won": "1", "Drawn": "0", "Lost": "2", "GF": "5", "GA": "4", "GD": "1", "Points": "3", "Position": 13},
  {"Team": "Burnley FC", "Played": "3", "Won": "1", "Drawn": "0", "Lost": "2", "GF": "4", "GA": "6", "GD": "-2", "Points": "3", "Position": 14},
  {"Team": "Brentford FC", "Played": "3", "Won": "1", "Drawn": "0", "Lost": "2", "GF": "3", "GA": "5", "GD": "-2", "Points": "3", "Position": 15},
  {"Team": "West Ham United", "Played": "3", "Won": "1", "Drawn": "0", "Lost": "2", "GF": "4", "GA": "8", "GD": "-4", "Points": "3", "Position": 16},
  {"Team": "Newcastle United", "Played": "3", "Won": "0", "Drawn": "2", "Lost": "1", "GF": "2", "GA": "3", "GD": "-1", "Points": "2", "Position": 17},
  {"Team": "Fulham FC", "Played": "3", "Won": "0", "Drawn": "2", "Lost": "1", "GF": "2", "GA": "4", "GD": "-2", "Points": "2", "Position": 18},
  {"Team": "Aston Villa", "Played": "3", "Won": "0", "Drawn": "1", "Lost": "2", "GF": "0", "GA": "4", "GD": "-4", "Points": "1", "Position": 19},
  {"Team": "Wolverhampton Wanderers", "Played": "3", "Won": "0", "Drawn": "0", "Lost": "3", "GF": "2", "GA": "8", "GD": "-6", "Points": "0", "Position": 20} 
]

    ]

    # Filter for target teams (now with person names)
    target_teams = ["Arsenal", "Chelsea", "Liverpool", "Manchester United", "Manchester City"]
    filtered_teams = []

    for team_data in full_table:
        for target in target_teams:
            if target.lower() in team_data["Team"].lower():
                filtered_teams.append(team_data)
                break

    return filtered_teams

if __name__ == "__main__":
    # Main entry point for the script

    # Prints custom messages and the EPL table
    print("=" * 80)
    print("\nMatthew 7:50")  # Custom message
    print("=" * 80)
    print("EPL Table")
    print("Match Day-19 = Whiskey")  # Custom message for match day 19
    print("Match Day-38 = Jersey")   # Custom message for match day 38
    print("=" * 80)

    # Fetch EPL table data (live or sample)
    epl_table = fetch_epl_table()

    if epl_table:
        # Print table header
        print(f"{'Pos':<3} {'Team':<30} {'P':<3} {'W':<3} {'D':<3} {'L':<3} {'GF':<3} {'GA':<3} {'GD':<4} {'Pts':<3}")
        print("-" * 80)

        # Print each team's stats in formatted columns
        for entry in epl_table:
            position = entry.get('Position', 0)
            print(f"{position:<3} {entry['Team']:<30} {entry['Played']:<3} {entry['Won']:<3} {entry['Drawn']:<3} {entry['Lost']:<3} {entry['GF']:<3} {entry['GA']:<3} {entry['GD']:<4} {entry['Points']:<3}")
    else:
        # If no data is available, print a message
        print("No data available.")
    print("=" * 80)
    print("=" * 80)