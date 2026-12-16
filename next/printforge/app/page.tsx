import Image from "next/image";

export default function Home() {
  return (
    <div className="home-page">
      <div className="main-content">
        <div>
          <p className="tagline"> YOUR GO-TO PLATFORM FOR 3D PRINTING FILES</p>
          <h1>
            Discover what&apos;s
            <br />
            possible with 3D
            <br />
            Printing
          </h1>
          <p className="description">
            Join our community of creators and explore a
            <br />
            vast library of user-submitted models.
          </p>
          <button>BROWSE MODELS</button>
        </div>
        <Image
          src="/3d-printing.png"
          alt="3D Printing Illustration"
          width={400}
          height={400}
          className="illustration"
        />
      </div>
    </div>
  );
}
