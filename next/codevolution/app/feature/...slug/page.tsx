type Props = {
  params: Promise<{ slug: string[] }>;
};

const Feature = async ({ params }: Props) => {
  const { slug } = await params;

  return (
    <div>
      <h1>Feature Page</h1>
      <p>This is the feature page.</p>
    </div>
  );
};

export default Feature;
