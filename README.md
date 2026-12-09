# What the app does and who it is for 
Our team created a television show rating and review database for television fans to evaluate shows and individual season ratings, as well as compare reviews across different genres. Our application will allow users to browse and compare various series, submit, alter, or delete their own reviews, as well as browse the reviews of other users. 


# How to run it locally

To run the application locally, clone the repository (`git clone <LINK_TO_GITHUB_REPOSITORY>` and `cd <PROJECT NAME>`), then create and activate a virtual environment using `python -m venv venv` (I personally used `python3 -m venv venv`) and `source venv/bin/activate`. Next, install the required packages with `pip install -r requirements.txt` and create a `.env` file in the root directory containing your `SECRET_KEY` and Neon `DATABASE_URL`. Set up the database by running the contents of `schema.sql` in the Neon SQL Editor, followed by `python manage.py migrate`. Finally, start the development server with `python manage.py runserver` and open the provided local address (`http://127.0.0.1:8000/`) in your browser.


# Behind the product- Where the app reads and writes

All reviews reads every rating together with the user who wrote it, the season, the show, and the show’s genre. Django’s select_related follows the foreign keys, so everything comes back in one query instead on one query per rating. My reviews does the same for only the user picked on, using the user_id kept in the session. If nobody is picked, it sends the visitor to the picker first. It’s edit and delete buttons link to the pages in reviews/rating_views.py. The dashboard uses aggregation. Django’s annotate with Count and Avg groups the ratings by show to get a count and an average score, groups them by genre to get a count, and computes the overall total and average. Shows with no ratings are listed last. These three pages only read from the database, they never write to it. 


# Our transaction and what it protects 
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
Ema used AI to generate values for each of our tables, troubleshoot Vercel deployment, and ensure synchrony between the schema and application in practice.  Shruthi used Claude AI to cross-check data between my work and group members’ work to ensure all information being entered was being updated live and synchronized. She also confirmed values and number of data entries, ensuring that git commits that were pushed with success. Veena used Claude AI to build starter base.html and first versions of three pages (all reviews, my reviews, dashboard), after thoroughly explaining the concept, requirements, what we wanted to include, how it should work.  She tested each page locally against the Neon Database and adjusted fonts, colors, and badges. Used Claude AI to divide up the work evenly, and help establish a step by step plan. We also used Claude AI to assist in the creation of our slides. 

# Contribution Summaries
Shruthi- Set up the Django project, connected it to the team's Neon database, and generated the models from the live tables. 
Built the user picker and the ratings create, edit and delete pages, including form validation with friendly 
messages for scores outside 1 to 10 and duplicate ratings. Wrote the transaction that keeps 'shows.rating_count' in sync 
with the ratings table, and tested it by forcing a failure and confirming nothing was saved. Performed multiple 
validation checks and stress tests to ensure no failures.

Ema- Designed the relational database schema (schema.sql), Entity-Relationship diagram, and seeded the team's Neon PostgreSQL database with sufficient rows across users, shows, seasons, and ratings. Built the shared navigation layout along with the Browse Shows page (including genre filtering) and Show Detail pages, and managed project infrastructure and Vercel production deployment—including configuring environment variables and authoring the README.md documentation.

Veena- Designed the site’s look and built the shared base template that every page extends, replacing the placeholder with a version that works with the rating pages. Built the All reviews page, which joins ratings, users, seasons, shows, and genres. Built the My reviews page which shows the picked user’s ratings with edit and delete links. Built the dashboard which uses GROUP BY to count and average ratings by show and by genre. 



