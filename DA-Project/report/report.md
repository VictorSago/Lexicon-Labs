# Budgets, ratings and genres in 3,201 films

*Data analysis & visualisation, project report. Victor Sago, 27 November 2026*

## Question

Three questions were asked of a table of 3,201 films:

- Do films with bigger budgets earn more?
- Do critics and audiences rate films alike?
- How do genres differ in ratings and in money?

They matter because a budget is decided before a film exists, and ratings shape how a film is received. The report also states how far the data can be trusted to answer them.

## The data

The data set is `movies.csv` from the vega-datasets collection (3,201 rows, 16 columns; one row is one film), together with `genre_groups.csv`, which assigns the 12 genres to 5 groups. No page that could be opened names who compiled the data or how the films were chosen. The data itself suggests that it was collected before October 2010: the latest release year is 2011, and no film is dated October or November 2010. The amounts in the money columns are given in full (the largest worldwide gross is about 2.77 billion), and the currency is not stated.

## What was done to the data

Three problems were fixed. 22 release dates that were a century too late (for example 2025 for a film from 1925) were corrected. 18 titles with garbled accents were repaired. 66 US and 47 worldwide gross values of 0, which cannot be real earnings, were replaced by missing values. In addition, the column `US DVD Sales` (82% missing) was dropped. There were no duplicated rows in the dataset. The genre table was merged on `Major Genre`: all 3,201 rows were kept, 2,926 were matched, and the 275 films without a genre were labelled `Unknown` and left out of genre comparisons. Six columns were created, among them the Rotten Tomatoes rating rescaled to 0–10 (`RT Rating (0-10)`), its gap to the IMDB rating (`Rating Gap`), and gross divided by budget (`Gross Multiple`). Medians are used throughout, because the worldwide gross is strongly skewed (mean 86.6 million, median 32.2 million).

## Findings

**1. Bigger budgets earn more in total, but not more per unit of budget.** The median worldwide gross rises from 5.3 million in the lowest budget group to 144.0 million in the highest (Spearman correlation 0.678, 3,146 films), and the correlation is positive in every decade with at least 50 films (0.23 to 0.88). The median gross divided by budget does not rise: it is 2.66 in the lowest group, 1.52 in the high-mid group and 1.94 in the highest. Of all films, 33.5% earned less than their budget.

![Figure 1. The median worldwide gross rises with every budget group, but the median gross per unit of budget does not.](chart2_budget_groups.png)

**2. Critics and audiences rank films alike, but rate them at different levels.** For the 2,260 films with both ratings, the correlation is 0.743 (Pearson) and 0.777 (Spearman). But the rescaled Rotten Tomatoes rating is lower than the IMDB rating for 61.2% of the films (median gap -0.80 points). Among the four largest genre groups, the median gap runs from -0.20 for drama to -1.90 for thriller & horror.

![Figure 2. The two ratings rise together, but most films lie above the diagonal: audiences rated them higher than critics did.](chart3_ratings.png)

**3. Ratings and money do not line up across genres.** Non-fiction (median IMDB rating 7.40) and drama (6.90) are rated highest, while action & adventure has the highest median gross (91.0 million), against 19.4 million for drama and 3.2 million for non-fiction. By gross per unit of budget, non-fiction ranks first (2.74) and drama last (1.38). Non-fiction rests on only 48 films.

![Figure 3. Audience ratings are highest for non-fiction and drama, while action & adventure earns the most.](chart5_genres.png)

## What the data cannot tell us

- **Causes.** The findings are associations. Nothing here shows that a bigger budget makes a film earn more.
- **Which films are missing.** How the films were selected is not documented. 60.1% of the films are from 2000 or later and only 7.9% from before 1980, so the results describe mainly recent films.
- **Comparable money.** Whether the amounts are adjusted for inflation is not documented, so amounts from different decades may not be comparable.
- **Missing values.** 55 films have no budget or gross and are left out of finding 1; 941 films lack one of the two ratings and are left out of finding 2; 275 films have no genre, which was far more common for older films.
- **Reliability of ratings.** 282 of the 2,988 films with an IMDB rating (9.4%) have fewer than 1,000 votes.
- **A claim that is not made:** that critics are harsher than audiences. Rotten Tomatoes reports the percentage of positive critic reviews and IMDB an average user score (Technology Policy Institute, 2017), so the sign of the gap does not show who is harsher.
- **The source.** Who made the data, the exact date of collection and how the films were matched across sources are not known.

## Conclusion

Bigger budgets bring bigger earnings, but not a better return per unit of budget. Critics and audiences largely agree on which films are better, but not on how good they are, and genres differ in ratings and money in different ways. These patterns describe one sample of films, collected around 2010 with an undocumented origin and selection, and should be read as descriptions and not as causes.

*Sources:*  
*vega-datasets:* [https://github.com/vega/vega-datasets](https://github.com/vega/vega-datasets)  
*Technology Policy Institute:* ["Rotten Tomatoes and IMDB Reviews Strongly Correlated With Movie Revenues"](https://techpolicyinstitute.org/publications/miscellaneous/rotten-tomatoes-and-imdb-reviews-strongly-correlated-with-movie-revenues/)
