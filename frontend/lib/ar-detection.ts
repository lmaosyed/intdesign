export async function checkARSupport(): Promise<boolean> {
  if (typeof window === "undefined") {
    return false;
  }

  const nav = navigator as Navigator & {
    xr?: { isSessionSupported: (mode: string) => Promise<boolean> };
  };

  if (!nav.xr) {
    return false;
  }

  try {
    return await nav.xr.isSessionSupported("immersive-ar");
  } catch {
    return false;
  }
}
