"use client";

import { useState, useTransition } from "react";
import { useRouter } from "next/navigation";

import { submitRenderJob } from "@/lib/api";
import type { FurnitureItem } from "@/lib/types";

type PreviewUploadFormProps = {
  item: FurnitureItem;
};

export function PreviewUploadForm({ item }: PreviewUploadFormProps) {
  const router = useRouter();
  const [roomPhoto, setRoomPhoto] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const handleSubmit = () => {
    if (!roomPhoto) {
      setError("Please upload a room photo to continue.");
      return;
    }

    setError(null);
    startTransition(async () => {
      try {
        const job = await submitRenderJob(item.id, roomPhoto);
        router.push(`/render/${job.job_id}?furniture=${item.id}`);
      } catch (submissionError) {
        setError(
          submissionError instanceof Error
            ? submissionError.message
            : "Something went wrong while creating the render job."
        );
      }
    });
  };

  return (
    <div className="upload-panel">
      <label className="upload-dropzone">
        <input
          type="file"
          accept="image/*"
          onChange={(event) => {
            const file = event.target.files?.[0] || null;
            setRoomPhoto(file);
            setPreviewUrl(file ? URL.createObjectURL(file) : null);
          }}
        />
        <span className="eyebrow">Room Photo</span>
        <strong>Upload the room image you want to preview.</strong>
        <span>We will use this as the base scene for the fallback render flow.</span>
      </label>

      {previewUrl ? (
        <div className="upload-preview-shell">
          <img src={previewUrl} alt="Uploaded room preview" className="upload-preview" />
        </div>
      ) : null}

      <div className="upload-meta">
        <div>
          <span className="eyebrow">Selected Furniture</span>
          <h3>{item.name}</h3>
          <p>{item.description}</p>
        </div>
        <button className="button button-solid" onClick={handleSubmit} disabled={isPending}>
          {isPending ? "Submitting..." : "Generate AI Preview"}
        </button>
      </div>

      {error ? <p className="form-error">{error}</p> : null}
    </div>
  );
}
