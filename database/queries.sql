
-- Query 1: Top 10 highest-rated restaurants
SELECT name, location, cuisines,
       MAX(rate) AS rating, MAX(votes) AS votes
FROM restaurants
WHERE rate IS NOT NULL AND votes >= 100
GROUP BY name, location, cuisines
ORDER BY rating DESC, votes DESC
LIMIT 10;

-- Query 2: Top 10 locations by restaurant count
SELECT location, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY location
ORDER BY total_restaurants DESC
LIMIT 10;

-- Query 3: Average rating by location
SELECT location,
       ROUND(AVG(rate), 2) AS average_rating,
       COUNT(rate) AS rated_restaurants
FROM restaurants
WHERE rate IS NOT NULL
GROUP BY location
HAVING COUNT(rate) >= 50
ORDER BY average_rating DESC
LIMIT 10;

-- Query 4: Online ordering availability
SELECT online_order, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY online_order
ORDER BY total_restaurants DESC;

-- Query 5: Top 10 most popular restaurants
SELECT name, location,
       MAX(votes) AS total_votes,
       MAX(rate) AS rating
FROM restaurants
GROUP BY name, location
ORDER BY total_votes DESC
LIMIT 10;

-- Query 6: Average cost by location
SELECT location,
       ROUND(AVG("approx_cost(for two people)"), 2) AS average_cost,
       COUNT(*) AS total_restaurants
FROM restaurants
WHERE "approx_cost(for two people)" IS NOT NULL
GROUP BY location
HAVING COUNT(*) >= 50
ORDER BY average_cost DESC
LIMIT 10;
