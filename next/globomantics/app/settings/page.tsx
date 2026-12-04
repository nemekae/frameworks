import Link from "next/link"

const Setting = () => {
  return (
    <>
      <h1>Profile & Password</h1>

      <h2>
        <Link href="profile">Profile</Link>
      </h2>
      <h2>
        <Link href="password">Password</Link>
      </h2>
    </>
  );
};

export default Setting
