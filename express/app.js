import express from 'express'
import { startups } from './data/data.js'
import { logger } from './middleware/logger.js'


const PORT = 8000;
const app = express();

app.get("/api", (req, res) => {
  let filteredData = startups;

  // Find out all the query parameter used using req.query
  const { industry, country, continent, is_seeking_funding, has_mvp } = req.query;

  //check the truthy query parameters
  if (industry) {
    filteredData = filteredData.filter(
      (startup) => startup.industry.toLowerCase() === industry.toLowerCase(),
    );
  }

  if (country) {
    filteredData = filteredData.filter(
      (startup) => startup.country.toLowerCase() === country.toLowerCase(),
    );
  }

  if (continent) {
    filteredData = filteredData.filter(
      (startup) => startup.continent.toLowerCase() === continent.toLowerCase(),
    );
  }

  if (is_seeking_funding !== undefined) {
    const seekingFunding = is_seeking_funding === "true";
    filteredData = filteredData.filter(
      (startup) => startup.is_seeking_funding === seekingFunding,
    );
  }

  if (has_mvp !== undefined) {
    const hasMvp = has_mvp === "true";
    filteredData = filteredData.filter((startup) => startup.has_mvp === hasMvp);
  }

  res.json(filteredData);
});

app.get("/api/:field/:term", (req, res) => {
  const { field, term } = req.params;

  // Only allow these fields
  const allowedFields = ["country", "continent", "industry"];

  if (!allowedFields.includes(field)) {
    return res
      .status(400)
      .json({ error: "Invalid field. Use country, continent, or industry." });
  }

  const filteredData = startups.filter(
    (startup) => startup[field].toLowerCase() === term.toLowerCase(),
  );

  res.json(filteredData);
});




app.listen(PORT, () => console.log(`Server running on port ${PORT}`));
