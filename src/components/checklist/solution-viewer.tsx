"use client";

import React, { useMemo } from "react";
import { renderLatexInHtml } from "@/lib/math-utils";
import { cn } from "@/lib/utils";

interface SolutionViewerProps {
  html: string;
  hideDiagrams?: boolean;
}

export const SolutionViewer = React.memo(function SolutionViewer({
  html,
  hideDiagrams = false,
}: SolutionViewerProps) {
  // Synchronously transform LaTeX within the solution HTML into KaTeX HTML.
  // Rendering during useMemo guarantees:
  // 1. Zero flash of raw unrendered LaTeX strings
  // 2. Full hydration immunity with zero virtual DOM mismatches
  // 3. React re-renders never wipe out KaTeX output
  const renderedHtml = useMemo(() => {
    return renderLatexInHtml(html);
  }, [html]);

  return (
    <div
      className={cn(
        "answer-content solution-viewer w-full min-w-0 max-w-[64rem] mx-auto space-y-3",
        hideDiagrams && "sol-hide-diagrams"
      )}
      dangerouslySetInnerHTML={{ __html: renderedHtml }}
    />
  );
});
