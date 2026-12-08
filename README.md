# What the app does and who it is for 
Our team created a television show rating and review database for television fans to evaluate individual seasons and compare overall show ratings across genres. Our application will allow users to browse and compare various series, submit, alter, or delete their own reviews, as well as browse the reviews of other users. 


# How to run it locally
Git clone the repository --> set up Python packages, run it, install pip requirements --> create env file with secret_key, database_url --> run server

# Behind the product- Where the app reads and writes, our transaction and what it protects 
Transaction: rating a season

When a user submits a rating, the app inserts a row into ratings and adds 1 to shows.rating_count for that show.
Deleting a rating removes the row and subtracts 1 (never below 0). Both steps run inside transaction.atomic() (see rate_season and
delete_rating in reviews/rating_views.py).

The counter and the ratings must always agree with each other, because if the insert succeeded but the counter update failed, 
the show would display a wrong count. The transaction makes both changes happen or neither.

To test our work, we temporarily raised an error between the two steps. Before: 32 ratings, show 1 count 5. After the error: 
32 ratings, show 1 count 5. Nothing was saved.

The browse page shows the rating count for every show, and storing it avoids joining shows, seasons and ratings and counting 
rows on each page load, so rating_count is stored.

The rating form (reviews/forms.py) rejects scores outside 1 to 10 and a second rating of the same season, with a message
on the page instead of an error page. The database CHECK and UNIQUE constraints are the last line of protection for the data.

The user picked on /pick-user/ is kept in a signed cookie, so edit and delete only work on that user's own ratings.

(Failure test:
Starting numbers
32 [(2, 5), (3, 5), (4, 5), (5, 4), (6, 3), (7, 2), (8, 3), (1,5)]

32 [(2, 5), (3, 5), (4, 5), (5, 4), (6, 3), (7, 2), (8, 3), (1, 5)]
)

# Additional features
Genre Filtering: Users can filter the TV show catalog by genre directly on the Browse Shows page.
User Profile Switcher: A "Pick a user" selector in the navigation bar stores the active user in session state so users and evaluators can test user-specific reviews and dashboards seamlessly.

# How AI was used 
Ema used AI to generate values for each of our tables and to troubleshoot Vercel deployment.  Shruthi used Claude AI to cross-check data between my work and group members’ work to ensure all information being entered was being updated live and synchronized. She also confirmed values and number of data entries, ensuring that git commits that were pushed with success.

# Contribution Summaries
Shruthi- Set up the Django project, connected it to the team's Neon database, and generated the models from the live tables. 
Built the user picker and the ratings create, edit and delete pages, including form validation with friendly 
messages for scores outside 1 to 10 and duplicate ratings. Wrote the transaction that keeps 'shows.rating_count' in sync 
with the ratings table, and tested it by forcing a failure and confirming nothing was saved. Performed multiple 
validation checks and stress tests to ensure no failures.


