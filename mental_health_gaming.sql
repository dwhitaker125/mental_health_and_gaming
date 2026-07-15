select rank_tier, COUNT(*) as player_count,
ROUND(AVG(loneliness_score), 2) as avg_loneliness_score,
ROUND(AVG(depression_indicator), 2) as avg_depression_indicator
FROM Gaming
group by rank_tier
order by avg_loneliness_score desc