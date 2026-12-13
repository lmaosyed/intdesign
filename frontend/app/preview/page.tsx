import { PreviewUploadForm } from "@/components/PreviewUploadForm";
import { getFurniture } from "@/lib/api";
import { resolveThumbnailUrl } from "@/lib/presentation";

type PreviewPageProps = {
  searchParams: Promise<{ id?: string }>;
};

export default async function PreviewPage({ searchParams }: PreviewPageProps) {
  const item = await getFurniture((await searchParams).id || "0f9db23a-0011-4bc5-8a90-1b4c54be2001");
  const imageUrl = resolveThumbnailUrl(item);

  return (
    <main className="preview-page">
      <div className="section-header" style={{ marginBottom: 28 }}>
        <div>
          <span className="eyebrow">Photo Fallback</span>
          <h1 className="section-title">
            Upload your room.
            <br />
            <em>Keep the flow moving.</em>
          </h1>
        </div>
        <p className="section-copy">
          This path is intentionally first-class. It covers unsupported devices and gives users a
          fast way to generate a render from the camera roll.
        </p>
      </div>

      <div className="preview-layout">
        <div className="detail-visual-shell">
          <img src={imageUrl} alt={item.name} className="detail-image" />
        </div>
        <PreviewUploadForm item={item} />
      </div>
    </main>
  );
}
