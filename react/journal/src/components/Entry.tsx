const Entry = () => {
  return (
    <article className="entry">
      <div className="entry-image">
        <img className="entry-img" src="mt-fiji.png" alt="Mount Fuji" />
      </div>
      <div className="entry-details">
        <div className="entry-location">
          <img src="marker.png" alt="Marker" />
          <span> JAPAN </span>
          <a
            href="https://example.com"
            target="_blank"
            rel="noopener noreferrer"
          >
            View on Google Maps
          </a>
        </div>
        <div className="entry-content">
          <h2>Mount Fuji</h2>
          <p>
            <b> 12 Jan, 2021 - 24 Jan, 2021</b>
          </p>
          <p>
            {" "}
            MountFuji is the tallest mountain in Japan, standing at 3,776 meters
            (12,389 feet). Mount Fuji is the single most popular tourist site in
            Japan, for both Japanese and foreign tourists.
          </p>
        </div>
      </div>
    </article>
  );
};

export default Entry;