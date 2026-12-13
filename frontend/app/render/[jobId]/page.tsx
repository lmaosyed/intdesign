import { RenderPreview } from "@/components/RenderPreview";
import { getFurniture } from "@/lib/api";

type RenderPageProps = {
  params: Promise<{ jobId: string }>;
  searchParams: Promise<{ furniture?: string }>;
};

export default async function RenderPage({ params, searchParams }: RenderPageProps) {
  const item = await getFurniture(
    (await searchParams).furniture || "0f9db23a-0011-4bc5-8a90-1b4c54be2001"
  );

  return (
    <main className="render-page">
      <div className="section-header" style={{ marginBottom: 20 }}>
        <div>
          <span className="eyebrow">Render Result</span>
          <h1 className="section-title">
            The preview is
            <br />
            <em>on its way.</em>
          </h1>
        </div>
        <p className="section-copy">
          This page polls the backend until the worker finishes, then swaps in the final image and
          keeps the product CTA close by.
        </p>
      </div>

      <RenderPreview jobId={(await params).jobId} item={item} />
    </main>
  );
}
