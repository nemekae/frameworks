import Link from "next/link"

const Conference = () => {
  return (
    <>
      <h1>Check out our: Sessions and Speakers</h1>

      <h2>
        <Link href="speakers">Speakers</Link>
      </h2>
      <h2>
        <Link href="sessions">Sessions</Link>
      </h2>
    </>
  );
};

export default Conference;
