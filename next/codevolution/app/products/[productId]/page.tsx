import { Suspense } from "react";

type Props = {
  params: Promise<{ productId: string; review: string }>;
};

const ReviewDetails = async ({ params }: Props) => {
  const { productId, review } = await params;

  return (
    <div>
      <h1>Details about product with ID: {productId}</h1>
      <p>Review ID: {review}</p>
    </div>
  );
};

const Review = ({ params }: Props) => {
  return (
    <Suspense fallback={<p>Loading review...</p>}>
      <ReviewDetails params={params} />
    </Suspense>
  );
};

export default Review;
