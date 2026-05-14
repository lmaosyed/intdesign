"use client";

import { useEffect, useState } from "react";
import Script from "next/script";

import { checkARSupport } from "@/lib/ar-detection";
import type { FurnitureItem } from "@/lib/types";
import { trackPlacement } from "@/lib/api";
import { resolveModelUrl, resolveThumbnailUrl } from "@/lib/presentation";

type ARSceneProps = {
  item: FurnitureItem;
};

type ArMode = "checking" | "model-viewer" | "legacy-8thwall" | "engine-binary";

const legacyAppKey = process.env.NEXT_PUBLIC_EIGHTHWALL_APP_KEY;
const engineScript = process.env.NEXT_PUBLIC_XR_ENGINE_SCRIPT_URL;
const eightFrameScript = process.env.NEXT_PUBLIC_8FRAME_SCRIPT_URL;

export function ARScene({ item }: ARSceneProps) {
  const [mode, setMode] = useState<ArMode>("checking");
  const modelUrl = resolveModelUrl(item);
  const posterUrl = resolveThumbnailUrl(item);

  useEffect(() => {
    let mounted = true;
    checkARSupport().then((supported) => {
      if (!mounted) return;
      if (!supported) {
        setMode("model-viewer");
        return;
      }
      if (engineScript && eightFrameScript) {
        setMode("engine-binary");
      } else if (legacyAppKey) {
        setMode("legacy-8thwall");
      } else {
        setMode("model-viewer");
      }
    });
    trackPlacement(item.id).catch(() => undefined);
    return () => {
      mounted = false;
    };
  }, [item.id]);

  if (mode === "checking") {
    return <div className="ar-loading">Checking device support for WebAR...</div>;
  }

  if (mode === "legacy-8thwall") {
    return (
      <div className="ar-scene-shell">
        <Script
          src={`https://apps.8thwall.com/xrweb?appKey=${legacyAppKey}`}
          strategy="beforeInteractive"
        />
        <Script
          src="https://cdn.8thwall.com/web/aframe/8frame-1.4.1.min.js"
          strategy="beforeInteractive"
        />
        <div className="ar-caption">
          Legacy 8th Wall mode is enabled from the supplied app key. Because 8th Wall changed
          its distribution model in 2026, verify the exact runtime against your live account
          before production launch.
        </div>
        <div className="ar-placeholder-stage">
          <div className="ar-grid" />
          <div className="ar-card-float">
            <span className="card-pill bright">AR Active</span>
            <h3>{item.name}</h3>
            <p>Pinch to scale, rotate, and tap to reposition once the real runtime is wired.</p>
          </div>
        </div>
      </div>
    );
  }

  if (mode === "engine-binary") {
    return (
      <div className="ar-scene-shell">
        <Script src={engineScript} strategy="beforeInteractive" />
        <Script src={eightFrameScript} strategy="beforeInteractive" />
        <div className="ar-caption">
          Local 8th Wall engine mode is configured. Drop the distributed engine binary URL into
          your env and use this shell for live floor placement testing.
        </div>
        <div className="ar-placeholder-stage">
          <div className="ar-grid" />
          <div className="ar-card-float">
            <span className="card-pill bright">Engine Ready</span>
            <h3>{item.name}</h3>
            <p>The full floor-detection scene can mount here once the engine assets are present.</p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="ar-scene-shell">
      <Script
        type="module"
        src="https://ajax.googleapis.com/ajax/libs/model-viewer/3.5.0/model-viewer.min.js"
      />
      <div className="ar-caption">
        Native AR fallback is active because 8th Wall is not connected yet. For the beta, each
        category uses a simplified furniture-shaped 3D model, and the AR button availability
        depends on your phone, browser, and whether you open the site over HTTPS.
      </div>
      <model-viewer
        src={modelUrl}
        poster={posterUrl}
        ar
        camera-controls
        auto-rotate
        shadow-intensity="1"
        ar-scale="fixed"
        className="model-viewer-shell"
      />
    </div>
  );
}
