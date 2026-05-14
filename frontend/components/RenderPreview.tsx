"use client";

import { useEffect, useMemo, useState } from "react";

import { getRenderStatus } from "@/lib/api";
import type { FurnitureItem, RenderStatus } from "@/lib/types";
import { resolveShopUrl } from "@/lib/presentation";

type RenderPreviewProps = {
  jobId: string;
  item: FurnitureItem;
};

export function RenderPreview({ jobId, item }: RenderPreviewProps) {
  const [state, setState] = useState<RenderStatus>({ status: "queued" });
  const shopUrl = resolveShopUrl(item);
  const resultUrl = useMemo(() => {
    if (!state.result_url) {
      return null;
    }

    try {
      const parsed = new URL(state.result_url);
      if (typeof window !== "undefined" && ["localhost", "127.0.0.1", "backend"].includes(parsed.hostname)) {
        parsed.protocol = window.location.protocol;
        parsed.hostname = window.location.hostname;
        parsed.port = "8000";
      }
      return parsed.toString();
    } catch {
      return state.result_url;
    }
  }, [state.result_url]);

  useEffect(() => {
    let active = true;
    let interval: number | undefined;

    const poll = async () => {
      try {
        const next = await getRenderStatus(jobId);
        if (!active) return;
        setState(next);
        if (next.status === "done" || next.status === "failed") {
          if (interval) window.clearInterval(interval);
        }
      } catch {
        if (!active) return;
        setState({ status: "failed", error_detail: "Unable to reach the backend render endpoint." });
        if (interval) window.clearInterval(interval);
      }
    };

    poll();
    interval = window.setInterval(poll, 3000);

    return () => {
      active = false;
      if (interval) window.clearInterval(interval);
    };
  }, [jobId]);

  const statusLabel = useMemo(() => {
    if (state.status === "queued") return "Queued for rendering";
    if (state.status === "processing") return "Compositing your room";
    if (state.status === "done") return "Preview ready";
    return "Render failed";
  }, [state.status]);

  return (
    <div className="render-shell">
      <div className="render-stage">
        {resultUrl ? (
          <img src={resultUrl} alt={`${item.name} rendered into a room`} className="render-result" />
        ) : (
          <div className="render-placeholder">
            <span className="eyebrow">{state.status === "failed" ? "Error" : "Processing"}</span>
            <h2>{statusLabel}</h2>
            <p>
              {state.status === "failed"
                ? state.error_detail || "The render pipeline stopped before finishing."
                : "The worker is building the final image. This page polls the backend automatically."}
            </p>
          </div>
        )}
      </div>

      <aside className="render-summary">
        <span className="eyebrow">Render Status</span>
        <h1>{statusLabel}</h1>
        <p>{item.name}</p>
        <div className="status-pills">
          <span className={`status-pill ${state.status}`}>{state.status}</span>
          <span className="status-pill neutral">Job {jobId.slice(0, 8)}</span>
        </div>
        <div className="detail-actions">
          {resultUrl ? (
            <>
              <a className="button button-solid" href={resultUrl} target="_blank" rel="noreferrer">
                Download Image
              </a>
              <a className="button button-outline" href={shopUrl} target="_blank" rel="noreferrer">
                View on Amazon
              </a>
            </>
          ) : (
            <a className="button button-outline" href={`/preview?id=${item.id}`}>
              Back to Upload
            </a>
          )}
        </div>
      </aside>
    </div>
  );
}
