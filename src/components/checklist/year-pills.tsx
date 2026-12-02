"use client";

import React from "react";
import { Badge } from "@/components/ui/badge";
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

  const getBadgeVariant = (year: string) => {
    switch (year) {
      case "2026":
      case "2025":
        return "year2025";
      case "2024":
        return "year2024";
      case "2023":
        return "year2023";
      case "2022":
        return "year2022";
      case "2019":
        return "year2019";
      default:
        return "secondary";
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
              "relative h-auto flex items-center gap-1 sm:gap-1.5 rounded-full px-2 sm:px-2.5 py-1 text-xs shrink-0 whitespace-nowrap transition-all focus:outline-none focus:ring-2 focus:ring-ring select-none cursor-pointer",
              isIncluded
                ? "font-semibold text-foreground bg-secondary shadow-2xs ring-1 ring-border/20 hover:bg-secondary/80"
                : "bg-transparent text-muted-foreground opacity-45 hover:opacity-75 hover:bg-secondary/40"
            )}
            title={
              isHidden
                ? `Click to show ${year} questions`
                : `Click to hide ${year} questions`
            }
          >
            <span className="relative z-10 flex items-center gap-1 sm:gap-1.5">
              <Badge
                variant={getBadgeVariant(year)}
                className={cn(
                  "font-heading text-[11px] sm:text-xs px-1.5 sm:px-2 py-0.5 transition-opacity",
                  isHidden && "opacity-65 line-through"
                )}
              >
                {year}
              </Badge>
              <span
                className={cn(
                  "font-heading tabular-nums text-xs sm:text-[13px]",
                  isHidden
                    ? "text-muted-foreground line-through"
                    : "text-foreground/80"
                )}
              >
                {stats.done}/{stats.total}
              </span>
            </span>
          </Button>
        );
      })}
    </div>
  );
});
