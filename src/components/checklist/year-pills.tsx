"use client";

import React from "react";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

interface YearPillsProps {
  years: string[];
  counts: Record<string, { done: number; total: number }>;
  hiddenYears: string[];
  onToggleYear: (year: string) => void;
}

export const YearPills = React.memo(function YearPills({
  years,
  counts,
  hiddenYears,
  onToggleYear,
}: YearPillsProps) {
  const hiddenSet = React.useMemo(() => new Set(hiddenYears), [hiddenYears]);

  const getYearColorClass = (year: string) => {
    switch (year) {
      case "2026":
        return "bg-[var(--badge-year-2026-bg)] text-[var(--badge-year-2026-fg)]";
      case "2025":
        return "bg-[var(--badge-year-2025-bg)] text-[var(--badge-year-2025-fg)]";
      case "2024":
        return "bg-[var(--badge-year-2024-bg)] text-[var(--badge-year-2024-fg)]";
      case "2023":
        return "bg-[var(--badge-year-2023-bg)] text-[var(--badge-year-2023-fg)]";
      case "2022":
        return "bg-[var(--badge-year-2022-bg)] text-[var(--badge-year-2022-fg)]";
      case "2019":
        return "bg-[var(--badge-year-2019-bg)] text-[var(--badge-year-2019-fg)]";
      case "Practice":
        return "bg-[var(--badge-practice-bg)] text-[var(--badge-practice-fg)]";
      default:
        return "bg-secondary text-secondary-foreground";
    }
  };

  return (
    <div className="flex items-center gap-1.5 sm:gap-2 flex-nowrap shrink-0 relative">
      {years.map((year) => {
        const stats = counts[year] || { done: 0, total: 0 };
        const isHidden = hiddenSet.has(year);
        const isIncluded = !isHidden;

        return (
          <Button
            key={year}
            type="button"
            variant="ghost"
            aria-pressed={isIncluded}
            onClick={() => onToggleYear(year)}
            className={cn(
              "relative h-auto inline-flex items-center gap-1.5 rounded-full px-2.5 sm:px-3 py-1 text-xs shrink-0 whitespace-nowrap transition-all focus:outline-none focus:ring-2 focus:ring-ring select-none cursor-pointer active:scale-[0.985]",
              isIncluded
                ? cn(
                    "font-semibold badge-sheen hover:brightness-95 dark:hover:brightness-110",
                    getYearColorClass(year)
                  )
                : "bg-secondary/45 text-muted-foreground opacity-50 line-through hover:opacity-80 hover:bg-secondary/70 hover:text-foreground"
            )}
            title={
              isHidden
                ? `Click to show ${year} questions`
                : `Click to hide ${year} questions`
            }
          >
            <span className="font-heading font-semibold tracking-tight">
              {year}
            </span>
            <span
              className={cn(
                "font-heading tabular-nums text-[11px] sm:text-xs font-medium",
                isIncluded ? "opacity-80" : "opacity-75"
              )}
            >
              {stats.done}/{stats.total}
            </span>
          </Button>
        );
      })}
    </div>
  );
});
