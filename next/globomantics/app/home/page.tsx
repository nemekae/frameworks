import Link from "next/link"

const Home = () => {
  return (
    <>
      <h1>Welcome to Globomantics</h1>

      <h2>
        <Link href="blog">Blog</Link>
      </h2>
      <h2>
        <Link href="conference">Conferences</Link>
      </h2>
      <h2>
        <Link href="settings">Settings</Link>
      </h2>
    </>
  );
};

export default Home;
