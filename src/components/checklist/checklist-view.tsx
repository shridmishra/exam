"use client";

import React, { useState, useEffect, useMemo, useRef, useDeferredValue, useCallback } from "react";
import { ProgressRing } from "./progress-ring";
import { YearPills } from "./year-pills";
import { ControlPanel } from "./control-panel";
import { QuestionCard, questionHasDiagrams } from "./question-card";
import { PersonalNotesEditor } from "./personal-notes-editor";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import {
  ChevronDownIcon,
  ChevronRightIcon,
  ChevronsDownIcon,
  ChevronsUpIcon,
} from "@/components/ui/icons";
import { toast } from "@/components/ui/sonner";
import { Question, ChecklistFilters, TopicCluster } from "@/types";
import { EXAM_YEARS } from "@/lib/constants";
import { cn } from "@/lib/utils";

function getYearBadgeVariant(year: string) {
  const y = String(year);
  if (y.toLowerCase() === "practice") return "practice" as const;
  if (y.startsWith("2026")) return "year2026" as const;
  if (y.startsWith("2025")) return "year2025" as const;
  if (y.startsWith("2024")) return "year2024" as const;
  if (y.startsWith("2023")) return "year2023" as const;
  if (y.startsWith("2022")) return "year2022" as const;
  if (y.startsWith("2019")) return "year2019" as const;
  return "secondary" as const;
}

interface ChecklistViewProps {
  questions: Question[];
  clusters?: TopicCluster[];
  unitTitles: Record<string, string>;
  subjectName?: string;
  storagePrefix?: string;
  onNotesCountChange?: (count: number) => void;
}

export function ChecklistView({
  questions,
  clusters,
  unitTitles,
  subjectName,
  storagePrefix = "geotech",
  onNotesCountChange,
}: ChecklistViewProps) {
  const STORAGE_KEY_COMPLETED = `${storagePrefix}_completed_questions`;
  const STORAGE_KEY_STARRED = `${storagePrefix}_starred_questions`;
  const STORAGE_KEY_LATER = `${storagePrefix}_later_questions`;
  const STORAGE_KEY_NOTES = `${storagePrefix}_custom_notes`;
  const STORAGE_KEY_FILTERS = `${storagePrefix}_checklist_filters`;
  const STORAGE_KEY_COLLAPSED_SETS = `${storagePrefix}_collapsed_repeat_sets`;
  const STORAGE_KEY_HIDE_DIAGRAMS = `${storagePrefix}_hide_diagrams`;

  // 1. Storage-synced states (clean slate for SSR & fresh users; loaded purely from user's own browser localStorage)
  const [completed, setCompleted] = useState<Set<string>>(() => new Set());
  const [starred, setStarred] = useState<Set<string>>(() => new Set());
  const [later, setLater] = useState<Set<string>>(() => new Set());
  const [notes, setNotes] = useState<Record<string, string>>({});
  const [hideAllDiagrams, setHideAllDiagrams] = useState(false);
  const [diagramOverrides, setDiagramOverrides] = useState<Record<string, boolean>>({});

  const [filters, setFilters] = useState<ChecklistFilters>({
    year: "all",
    unit: "all",
    repeated: "all",
    type: "all",
    marks: "all",
    status: "all",
    search: "",
    hiddenYears: [],
  });

  const hasHydratedRef = useRef(false);

  // Dynamic cluster loading: only loaded on-demand when repeated mode is active
  const [loadedClusters, setLoadedClusters] = useState<TopicCluster[]>(clusters || []);

  useEffect(() => {
    if (clusters && clusters.length > 0) {
      setLoadedClusters(clusters);
      return;
    }

    if (filters.repeated !== "all" && loadedClusters.length === 0) {
      if (storagePrefix === "dhs") {
        import("@/data/dhs_canonical.json").then((m) =>
          setLoadedClusters(m.default as TopicCluster[])
        );
      } else if (storagePrefix === "rcc") {
        import("@/data/rcc_canonical.json").then((m) =>
          setLoadedClusters((m.default as unknown) as TopicCluster[])
        );
      } else if (storagePrefix === "sa_2") {
        import("@/data/sa_2_canonical.json").then((m) =>
          setLoadedClusters((m.default as unknown) as TopicCluster[])
        );
      } else if (storagePrefix === "sa_1") {
        import("@/data/sa_1_canonical.json").then((m) =>
          setLoadedClusters((m.default as unknown) as TopicCluster[])
        );
      } else if (storagePrefix === "geotech_1") {
        import("@/data/geotech_1_canonical.json").then((m) =>
          setLoadedClusters((m.default as unknown) as TopicCluster[])
        );
      } else if (storagePrefix === "water") {
        import("@/data/water_canonical.json").then((m) =>
          setLoadedClusters((m.default as unknown) as TopicCluster[])
        );
      } else {
        import("@/data/canonical.json").then((m) =>
          setLoadedClusters(m.default as TopicCluster[])
        );
      }
    }
  }, [filters.repeated, clusters, loadedClusters.length, storagePrefix]);

  // Sync state from localStorage after mount
  useEffect(() => {
    try {
      const validIds = new Set(questions.map((q) => q.id));

      const savedCompleted = localStorage.getItem(STORAGE_KEY_COMPLETED);
      if (savedCompleted) {
        try {
          const parsed = JSON.parse(savedCompleted);
          if (Array.isArray(parsed)) {
            // Strictly sanitize against current subject question IDs
            const sanitized = parsed.filter((id: string) => validIds.has(id));
            setCompleted(new Set(sanitized));
            // Self-healing: if localStorage was contaminated with foreign IDs, clean it up immediately
            if (sanitized.length !== parsed.length) {
              localStorage.setItem(
                STORAGE_KEY_COMPLETED,
                JSON.stringify(sanitized)
              );
            }
          }
        } catch (e) {
          console.warn("Error parsing completed questions:", e);
        }
      }
      const savedStarred = localStorage.getItem(STORAGE_KEY_STARRED);
      if (savedStarred) {
        try {
          const parsed = JSON.parse(savedStarred);
          if (Array.isArray(parsed)) {
            setStarred(new Set(parsed.filter((id: string) => validIds.has(id))));
          }
        } catch (e) {
          console.warn("Error parsing starred questions:", e);
        }
      }

      const savedLater = localStorage.getItem(STORAGE_KEY_LATER);
      if (savedLater) {
        try {
          const parsed = JSON.parse(savedLater);
          if (Array.isArray(parsed)) {
            setLater(new Set(parsed.filter((id: string) => validIds.has(id))));
          }
        } catch (e) {
          console.warn("Error parsing later questions:", e);
        }
      }

      const savedNotes = localStorage.getItem(STORAGE_KEY_NOTES);
      if (savedNotes) {
        try {
          setNotes(JSON.parse(savedNotes));
        } catch (e) {
          console.warn("Error parsing notes:", e);
        }
      }

      const savedFilters = localStorage.getItem(STORAGE_KEY_FILTERS);
      if (savedFilters) {
        try {
          const parsed = JSON.parse(savedFilters);
          setFilters({
            year: "all",
            unit: "all",
            repeated: "all",
            type: "all",
            marks: "all",
            status: "all",
            search: "",
            ...parsed,
            hiddenYears: Array.isArray(parsed?.hiddenYears)
              ? parsed.hiddenYears
              : [],
          });
        } catch (e) {
          console.warn("Error parsing filters:", e);
        }
      }

      const savedCollapsedSets = localStorage.getItem(STORAGE_KEY_COLLAPSED_SETS);
      if (savedCollapsedSets) {
        try {
          const parsed = JSON.parse(savedCollapsedSets);
          if (Array.isArray(parsed)) {
            setCollapsedTopicSets(new Set(parsed.filter((k) => typeof k === "string")));
          }
        } catch (e) {
          console.warn("Error parsing collapsed sets:", e);
        }
      }

      const savedHideDiagrams = localStorage.getItem(STORAGE_KEY_HIDE_DIAGRAMS);
      if (savedHideDiagrams === "true") {
        setHideAllDiagrams(true);
      }
    } catch (e) {
      console.warn("Error loading checklist state from localStorage:", e);
    } finally {
      hasHydratedRef.current = true;
    }
  }, [
    storagePrefix,
    questions,
    STORAGE_KEY_COMPLETED,
    STORAGE_KEY_STARRED,
    STORAGE_KEY_LATER,
    STORAGE_KEY_NOTES,
    STORAGE_KEY_FILTERS,
    STORAGE_KEY_COLLAPSED_SETS,
    STORAGE_KEY_HIDE_DIAGRAMS,
  ]);

  // Notify parent of notes count
  useEffect(() => {
    const count = Object.keys(notes).filter((k) => notes[k]?.trim()).length;
    onNotesCountChange?.(count);
  }, [notes, onNotesCountChange]);

  // Save filters to localStorage only after hydration has completed (debounced to avoid main-thread blocking on rapid typing)
  useEffect(() => {
    if (!hasHydratedRef.current) return;
    const timer = setTimeout(() => {
      try {
        localStorage.setItem(STORAGE_KEY_FILTERS, JSON.stringify(filters));
      } catch (e) {
        console.warn("Error saving filters:", e);
      }
    }, 300);

    return () => clearTimeout(timer);
  }, [filters, STORAGE_KEY_FILTERS]);

  // Accordion state
  const [openCards, setOpenCards] = useState<Set<string>>(new Set());
  const [collapsedTopicSets, setCollapsedTopicSets] = useState<Set<string>>(
    () => new Set()
  );
  const [editingQuestion, setEditingQuestion] = useState<Question | null>(null);

  // Question map for quick lookup and toast metadata
  const questionMap = useMemo(() => {
    const map = new Map<string, Question>();
    questions.forEach((q) => map.set(q.id, q));
    return map;
  }, [questions]);

  const getQNumberLabel = (q?: { q_no?: string }) => {
    if (!q?.q_no) return "Question";
    return q.q_no.startsWith("Q.") ? q.q_no : `Q.${q.q_no}`;
  };

  // Toggle handlers wrapped in useCallback to avoid recreating closures on re-render
  const toggleComplete = useCallback((id: string) => {
    const q = questionMap.get(id);
    const qLabel = getQNumberLabel(q);

    setCompleted((prev) => {
      const next = new Set(prev);
      const isNowCompleted = !next.has(id);
      if (next.has(id)) next.delete(id);
      else next.add(id);

      try {
        localStorage.setItem(STORAGE_KEY_COMPLETED, JSON.stringify([...next]));
      } catch (e) {
        console.warn("Error saving completed:", e);
      }

      if (isNowCompleted) {
        toast.success(`Completed ${qLabel}`, {
          description: q ? `${q.year} • Unit ${q.unit} (${q.marks}M)` : "Marked as completed",
          action: {
            label: "Undo",
            onClick: () => toggleComplete(id),
          },
        });
      } else {
        toast.info(`Marked ${qLabel} as incomplete`);
      }

      return next;
    });
  }, [questionMap, STORAGE_KEY_COMPLETED]);

  const toggleStar = useCallback((id: string) => {
    const q = questionMap.get(id);
    const qLabel = getQNumberLabel(q);

    setStarred((prev) => {
      const next = new Set(prev);
      const isNowStarred = !next.has(id);
      if (next.has(id)) next.delete(id);
      else next.add(id);

      try {
        localStorage.setItem(STORAGE_KEY_STARRED, JSON.stringify([...next]));
      } catch (e) {
        console.warn("Error saving starred:", e);
      }

      if (isNowStarred) {
        toast.success(`Starred ${qLabel}`, {
          description: "Added to priority revision list",
        });
      } else {
        toast.info(`Unstarred ${qLabel}`);
      }

      return next;
    });
  }, [questionMap, STORAGE_KEY_STARRED]);

  const toggleLater = useCallback((id: string) => {
    const q = questionMap.get(id);
    const qLabel = getQNumberLabel(q);

    setLater((prev) => {
      const next = new Set(prev);
      const isNowLater = !next.has(id);
      if (next.has(id)) next.delete(id);
      else next.add(id);

      try {
        localStorage.setItem(STORAGE_KEY_LATER, JSON.stringify([...next]));
      } catch (e) {
        console.warn("Error saving later:", e);
      }

      if (isNowLater) {
        toast.success(`Saved ${qLabel} for later`, {
          description: "Question hidden from checklist. View via Status > Later.",
          action: {
            label: "View Later",
            onClick: () => setFilters((prev) => ({ ...prev, status: "later" })),
          },
        });
      } else {
        toast.info(`Restored ${qLabel} to checklist`, {
          action: {
            label: "View Checklist",
            onClick: () => setFilters((prev) => ({ ...prev, status: "all" })),
          },
        });
      }

      return next;
    });
  }, [questionMap, STORAGE_KEY_LATER]);

  const handleSaveNote = useCallback((questionId: string, noteText: string) => {
    const q = questionMap.get(questionId);
    const qLabel = getQNumberLabel(q);

    setNotes((prev) => {
      const next = { ...prev };
      if (!noteText.trim()) {
        delete next[questionId];
        toast.info(`Personal note removed for ${qLabel}`);
      } else {
        next[questionId] = noteText;
        toast.success(`Personal note saved for ${qLabel}`, {
          description: "Your custom notes are saved locally",
        });
      }

      try {
        localStorage.setItem(STORAGE_KEY_NOTES, JSON.stringify(next));
      } catch (e) {
        console.warn("Error saving notes:", e);
      }

      return next;
    });
  }, [questionMap, STORAGE_KEY_NOTES]);

  const toggleCard = useCallback((id: string) => {
    setOpenCards((prev) => {
      const next = new Set(prev);
      if (next.has(id)) next.delete(id);
      else next.add(id);
      return next;
    });
  }, []);

  const handleResetProgress = () => {
    if (
      window.confirm(
        "Reset all completed questions for this subject? This clears your progress in this browser."
      )
    ) {
      setCompleted(new Set());
      try {
        localStorage.removeItem(STORAGE_KEY_COMPLETED);
      } catch (e) {
        console.warn("Error clearing completed questions:", e);
      }
      toast.success("Progress reset successfully", {
        description: "All completed marks cleared for this subject",
      });
    }
  };

  // Dynamic Year List based on questions present in subject
  const years = useMemo(() => {
    const setY = new Set<string>();
    questions.forEach((q) => {
      if (q.year) setY.add(String(q.year));
    });
    if (setY.size === 0) return ["2025", "2024", "2023", "2022"];
    return Array.from(setY).sort((a, b) => {
      const numA = parseInt(a, 10) || 0;
      const numB = parseInt(b, 10) || 0;
      if (numB !== numA) return numB - numA;
      return a.localeCompare(b);
    });
  }, [questions]);

  const isLaterFilter = filters.status === "later";

  const hiddenYears = useMemo(
    () => filters.hiddenYears ?? [],
    [filters.hiddenYears]
  );
  const hiddenYearsSet = useMemo(() => new Set(hiddenYears), [hiddenYears]);
  const hasHiddenYears = hiddenYearsSet.size > 0;

  const visibleYears = useMemo(
    () => years.filter((y) => !hiddenYearsSet.has(y)),
    [years, hiddenYearsSet]
  );

  const visibleExamYears = useMemo(
    () => visibleYears.filter((y) => /^\d{4}$/.test(y)),
    [visibleYears]
  );

  // Active-year questions (excluding questions belonging to toggled-off years)
  const visibleYearQuestions = useMemo(
    () =>
      hiddenYearsSet.size === 0
        ? questions
        : questions.filter((q) => !hiddenYearsSet.has(String(q.year))),
    [questions, hiddenYearsSet]
  );

  // Total completed questions belonging strictly to this subject (excluding postponed and hidden-year questions)
  const completedCount = useMemo(
    () =>
      visibleYearQuestions.filter((q) => !later.has(q.id) && completed.has(q.id))
        .length,
    [visibleYearQuestions, completed, later]
  );

  // Active question count excluding questions postponed for later and hidden years
  const activeQuestionsCount = useMemo(
    () => visibleYearQuestions.filter((q) => !later.has(q.id)).length,
    [visibleYearQuestions, later]
  );

  // Total questions saved for later (within visible years)
  const laterCount = useMemo(
    () => visibleYearQuestions.filter((q) => later.has(q.id)).length,
    [visibleYearQuestions, later]
  );

  const yearCounts = useMemo(() => {
    const counts: Record<string, { done: number; total: number }> = {};
    for (const y of years) {
      counts[y] = { done: 0, total: 0 };
    }
    for (const q of questions) {
      // In Later mode, tally deferred questions; otherwise tally active questions only
      if (isLaterFilter) {
        if (!later.has(q.id)) continue;
      } else {
        if (later.has(q.id)) continue;
      }
      const y = String(q.year);
      if (!counts[y]) {
        counts[y] = { done: 0, total: 0 };
      }
      counts[y].total++;
      if (completed.has(q.id)) {
        counts[y].done++;
      }
    }
    return counts;
  }, [years, questions, completed, later, isLaterFilter]);

  // Precompute map of cluster_id -> sorted distinct question years
  const clusterYearsMap = useMemo(() => {
    const map = new Map<string, string[]>();
    const qMap = new Map(questions.map((q) => [q.id, q]));

    // 1. Derive directly from actual exam questions (4-digit years) sharing a cluster_id
    const liveClusterYears = new Map<string, Set<string>>();
    for (const q of questions) {
      if (!q.cluster_id || !q.year) continue;
      if (!/^\d{4}$/.test(String(q.year))) continue;
      let ySet = liveClusterYears.get(q.cluster_id);
      if (!ySet) {
        ySet = new Set<string>();
        liveClusterYears.set(q.cluster_id, ySet);
      }
      ySet.add(String(q.year));
    }
    for (const [cid, ySet] of liveClusterYears.entries()) {
      map.set(
        cid,
        Array.from(ySet).sort((a, b) => Number(b) - Number(a))
      );
    }

    // 2. Fill any remaining clusters from loadedClusters
    if (loadedClusters && loadedClusters.length > 0) {
      for (const c of loadedClusters) {
        if (map.has(c.id)) continue;
        if (c.questions && c.questions.length > 0) {
          const ySet = new Set<string>();
          for (const item of c.questions) {
            const qid = typeof item === "string" ? item : item.id;
            const matched = qMap.get(qid);
            if (matched?.year) ySet.add(String(matched.year));
          }
          if (ySet.size > 0) {
            map.set(
              c.id,
              Array.from(ySet).sort((a, b) => Number(b) - Number(a))
            );
            continue;
          }
        }
        if (c.years && c.years.length > 0) {
          map.set(
            c.id,
            Array.from(new Set(c.years.map(String))).sort(
              (a, b) => Number(b) - Number(a)
            )
          );
        }
      }
    }

    return map;
  }, [loadedClusters, questions]);

  // Recompute per-question repeat years & multiplier dynamically when any year is hidden
  const effectiveRepeatMap = useMemo(() => {
    const map = new Map<
      string,
      { repeatYears: string[]; multiplier: string; isRepeated: boolean }
    >();

    for (const q of questions) {
      const clusterYears = q.cluster_id
        ? clusterYearsMap.get(q.cluster_id)
        : undefined;
      const hasClusterSource = Boolean(clusterYears && clusterYears.length > 0);

      const rawYears = hasClusterSource
        ? clusterYears!
        : q.repeat_years && q.repeat_years.length > 0
        ? q.repeat_years
        : [q.year];

      const uniqueSortedRaw = Array.from(new Set(rawYears.map(String))).sort(
        (a, b) => Number(b) - Number(a)
      );

      const activeYears =
        hiddenYearsSet.size === 0
          ? uniqueSortedRaw
          : uniqueSortedRaw.filter((y) => !hiddenYearsSet.has(y));

      const rawMultNum = parseInt(q.repeat_multiplier || "", 10);
      const rawMult =
        !Number.isNaN(rawMultNum) && rawMultNum > 1
          ? `${Math.min(rawMultNum, visibleExamYears.length)}x`
          : uniqueSortedRaw.length > 1
          ? `${Math.min(uniqueSortedRaw.length, visibleExamYears.length)}x`
          : "1x";

      const canDeriveFromActive =
        hasClusterSource || uniqueSortedRaw.length > 1 || hiddenYearsSet.size > 0;

      const activeCount = Math.min(activeYears.length, visibleExamYears.length);
      const multiplier = canDeriveFromActive
        ? activeCount > 1
          ? `${activeCount}x`
          : "1x"
        : rawMult;

      const isRepeated = multiplier.toLowerCase() !== "1x";

      map.set(q.id, {
        repeatYears: activeYears.length > 0 ? activeYears : [String(q.year)],
        multiplier,
        isRepeated,
      });
    }

    return map;
  }, [questions, clusterYearsMap, hiddenYearsSet, visibleExamYears.length]);

  const availableRepeatTiers = useMemo(() => {
    const present = new Set<string>();
    for (const q of visibleYearQuestions) {
      const mult = (effectiveRepeatMap.get(q.id)?.multiplier || "1x").toLowerCase();
      if (mult !== "1x" && /^\d+x$/.test(mult)) {
        present.add(mult);
      }
    }
    return Array.from(present).sort(
      (a, b) => parseInt(b, 10) - parseInt(a, 10)
    );
  }, [visibleYearQuestions, effectiveRepeatMap]);

  useEffect(() => {
    if (!hasHydratedRef.current) return;
    if (
      filters.repeated !== "all" &&
      filters.repeated !== "repeated" &&
      !availableRepeatTiers.includes(filters.repeated.toLowerCase())
    ) {
      setFilters((prev) => ({
        ...prev,
        repeated: availableRepeatTiers.length > 0 ? "repeated" : "all",
      }));
    }
  }, [filters.repeated, availableRepeatTiers]);

  // Deferred search value to ensure responsive 60fps/120fps input typing
  const deferredSearch = useDeferredValue(filters.search);

  // Pre-computed lowercase searchable index for sub-millisecond filtering without string allocations
  const searchableTextMap = useMemo(() => {
    const map = new Map<string, string>();
    for (const q of questions) {
      map.set(
        q.id,
        `${q.q_no} ${q.question} ${q.topic} ${q.unit_name} ${q.solution || q.formatted_solution || ""}`.toLowerCase()
      );
    }
    return map;
  }, [questions]);

  // Filtered questions
  const filteredQuestions = useMemo(() => {
    const searchQuery = deferredSearch ? deferredSearch.toLowerCase().trim() : "";

    return questions.filter((q) => {
      // 0. Hidden years toggle
      if (hiddenYearsSet.has(String(q.year))) return false;

      // 1. Year filter
      if (filters.year !== "all" && q.year !== filters.year) return false;

      // 2. Unit filter
      if (filters.unit !== "all" && String(q.unit) !== filters.unit)
        return false;

      // 3. Repeated filter (using active-year-adjusted repeat info)
      const repeatInfo = effectiveRepeatMap.get(q.id);
      const qMult = (repeatInfo?.multiplier || "1x").toLowerCase();
      const qIsRepeated = repeatInfo?.isRepeated ?? false;
      if (filters.repeated === "repeated") {
        if (!qIsRepeated && qMult === "1x") return false;
      } else if (filters.repeated !== "all") {
        if (qMult !== filters.repeated.toLowerCase()) return false;
      }

      // 4. Type filter
      if (
        filters.type !== "all" &&
        !q.type.toLowerCase().includes(filters.type.toLowerCase())
      )
        return false;

      // 5. Marks filter
      if (filters.marks === "2" && q.marks !== 2) return false;
      if (filters.marks === "3" && q.marks !== 3 && q.marks !== 4) return false;
      if (filters.marks === "7" && q.marks !== 7 && q.marks !== 6 && q.marks !== 8) return false;
      if (filters.marks === "14" && (q.marks < 10 || q.marks === undefined)) return false;

      // 6. Status filter
      if (filters.status === "later") {
        // In "later" view, show only questions marked for later
        if (!later.has(q.id)) return false;
      } else {
        // In all checklist views, questions marked for later are excluded
        if (later.has(q.id)) return false;

        if (filters.status === "incomplete" && completed.has(q.id)) return false;
        if (filters.status === "completed" && !completed.has(q.id)) return false;
        if (filters.status === "starred" && !starred.has(q.id)) return false;
      }

      // 7. Search filter (using fast index lookup)
      if (searchQuery) {
        const text = searchableTextMap.get(q.id) || "";
        if (!text.includes(searchQuery)) return false;
      }

      return true;
    });
  }, [
    questions,
    filters,
    deferredSearch,
    completed,
    starred,
    later,
    searchableTextMap,
    hiddenYearsSet,
    effectiveRepeatMap,
  ]);

  const allVisibleExpanded =
    filteredQuestions.length > 0 &&
    filteredQuestions.every((q) => openCards.has(q.id));

  const hasAnyDiagrams = useMemo(
    () => questions.some((q) => questionHasDiagrams(q)),
    [questions]
  );

  const handleToggleHideAllDiagrams = useCallback(() => {
    const next = !hideAllDiagrams;
    setHideAllDiagrams(next);
    setDiagramOverrides({});
    try {
      localStorage.setItem(STORAGE_KEY_HIDE_DIAGRAMS, String(next));
    } catch (e) {
      console.warn("Error saving hide diagrams preference:", e);
    }
    toast.info(next ? "All diagrams hidden" : "All diagrams shown");
  }, [hideAllDiagrams, STORAGE_KEY_HIDE_DIAGRAMS]);

  const toggleQuestionDiagrams = useCallback(
    (id: string) => {
      setDiagramOverrides((prev) => {
        const currentHidden = prev[id] ?? hideAllDiagrams;
        const nextHidden = !currentHidden;
        const next = { ...prev };
        if (nextHidden === hideAllDiagrams) {
          delete next[id];
        } else {
          next[id] = nextHidden;
        }
        return next;
      });
    },
    [hideAllDiagrams]
  );

  const handleToggleExpandAll = useCallback(() => {
    if (allVisibleExpanded) {
      setOpenCards(new Set());
      toast.info("Collapsed all questions");
    } else {
      setOpenCards(new Set(filteredQuestions.map((q) => q.id)));
      toast.info(`Expanded ${filteredQuestions.length} questions`);
    }
  }, [allVisibleExpanded, filteredQuestions]);

  const handleToggleHiddenYear = useCallback(
    (year: string) => {
      setFilters((prev) => {
        const prevHidden = prev.hiddenYears ?? [];
        const isCurrentlyHidden = prevHidden.includes(year);
        const nextHidden = isCurrentlyHidden
          ? prevHidden.filter((y) => y !== year)
          : [...prevHidden, year];

        const remainingYearsCount = years.filter(
          (y) => !nextHidden.includes(y)
        ).length;

        let nextYear = prev.year;
        if (!isCurrentlyHidden && nextYear === year) {
          nextYear = "all";
        }

        let nextRepeated = prev.repeated;
        if (nextRepeated !== "all" && nextRepeated !== "repeated") {
          const tierNum = parseInt(nextRepeated, 10);
          if (!Number.isNaN(tierNum) && tierNum > remainingYearsCount) {
            nextRepeated = remainingYearsCount >= 2 ? "repeated" : "all";
          }
        }

        return {
          ...prev,
          hiddenYears: nextHidden,
          year: nextYear,
          repeated: nextRepeated,
        };
      });
    },
    [years]
  );

  const handleResetFilters = useCallback(() => {
    setFilters({
      year: "all",
      unit: "all",
      repeated: "all",
      type: "all",
      marks: "all",
      status: "all",
      search: "",
      hiddenYears: [],
    });
    toast.info("Filters reset to default");
  }, []);

  // Check if "Most Repeated" mode is active
  const isRepeatedMode = filters.repeated !== "all";

  // Frequency tier organization for Repeated mode
  const repeatedTierSections = useMemo(() => {
    if (!isRepeatedMode) return null;

    // Cluster map
    const clusterMap = new Map<string, TopicCluster>();
    for (const c of loadedClusters) {
      clusterMap.set(c.id, c);
    }

    // Group filtered questions by tier -> unit -> cluster
    const tiers: {
      tierMultiplier: string;
      badgeVariant: "repeat5x" | "repeat4x" | "repeat3x" | "repeat2x";
      units: {
        unitNum: number;
        unitTitle: string;
        topics: {
          topicKey: string;
          cluster: TopicCluster | null;
          title: string;
          questions: Question[];
        }[];
      }[];
    }[] = [];

    const tierConfigs = [
      {
        mult: "5x",
        variant: "repeat5x" as const,
      },
      {
        mult: "4x",
        variant: "repeat4x" as const,
      },
      {
        mult: "3x",
        variant: "repeat3x" as const,
      },
      {
        mult: "2x",
        variant: "repeat2x" as const,
      },
    ];

    for (const cfg of tierConfigs) {
      if (filters.repeated !== "all" && filters.repeated !== "repeated" && filters.repeated !== cfg.mult) {
        continue;
      }

      const tierQuestions = filteredQuestions.filter((q) => {
        const qMult = (
          effectiveRepeatMap.get(q.id)?.multiplier || "1x"
        ).toLowerCase();
        return qMult === cfg.mult.toLowerCase();
      });
      if (tierQuestions.length === 0) continue;

      // Group by Unit (when viewing all units, keep canonical clusters in their primary cluster.unit so cross-unit clusters stay together)
      const unitGroups: Record<number, Question[]> = {};
      for (const q of tierQuestions) {
        const cluster = q.cluster_id ? clusterMap.get(q.cluster_id) : undefined;
        const groupUnit =
          filters.unit === "all" ? (cluster?.unit ?? q.unit) : q.unit;
        if (!unitGroups[groupUnit]) unitGroups[groupUnit] = [];
        unitGroups[groupUnit].push(q);
      }

      const unitList = Object.keys(unitGroups)
        .map(Number)
        .sort((a, b) => a - b)
        .map((uNum) => {
          const uQs = unitGroups[uNum];
          // Group by canonical cluster or topic
          const topicMap: Record<string, Question[]> = {};
          for (const q of uQs) {
            const key = q.cluster_id || q.topic;
            if (!topicMap[key]) topicMap[key] = [];
            topicMap[key].push(q);
          }

          const topics = Object.entries(topicMap).map(([key, qList]) => {
            const cluster = clusterMap.get(key) || null;
            const title = cluster?.title || qList[0].topic;
            // Sort questions chronologically 2025 -> 2024 -> 2023 -> 2022, with Practice after exam years
            qList.sort((a, b) => {
              const numA = parseInt(a.year, 10) || 0;
              const numB = parseInt(b.year, 10) || 0;
              if (numB !== numA) return numB - numA;
              return String(a.year).localeCompare(String(b.year));
            });
            return {
              topicKey: `${cfg.mult}::${uNum}::${key}`,
              cluster,
              title,
              questions: qList,
            };
          });

          return {
            unitNum: uNum,
            unitTitle: unitTitles[String(uNum)] || `Unit ${uNum}`,
            topics,
          };
        });

      tiers.push({
        tierMultiplier: cfg.mult,
        badgeVariant: cfg.variant,
        units: unitList,
      });
    }

    return tiers;
  }, [
    isRepeatedMode,
    filteredQuestions,
    loadedClusters,
    unitTitles,
    filters.repeated,
    filters.unit,
    effectiveRepeatMap,
  ]);

  const collapsibleTopicKeys = useMemo(() => {
    if (!repeatedTierSections) return [];
    const keys: string[] = [];
    for (const tier of repeatedTierSections) {
      for (const u of tier.units) {
        for (const t of u.topics) {
          if (t.questions.length > 1) keys.push(t.topicKey);
        }
      }
    }
    return keys;
  }, [repeatedTierSections]);

  const allSetsCollapsed =
    collapsibleTopicKeys.length > 0 &&
    collapsibleTopicKeys.every((k) => collapsedTopicSets.has(k));

  const persistCollapsedSets = useCallback(
    (next: Set<string>) => {
      try {
        localStorage.setItem(
          STORAGE_KEY_COLLAPSED_SETS,
          JSON.stringify([...next])
        );
      } catch (e) {
        console.warn("Error saving collapsed sets:", e);
      }
    },
    [STORAGE_KEY_COLLAPSED_SETS]
  );

  const toggleTopicSet = useCallback(
    (topicKey: string) => {
      setCollapsedTopicSets((prev) => {
        const next = new Set(prev);
        if (next.has(topicKey)) next.delete(topicKey);
        else next.add(topicKey);
        persistCollapsedSets(next);
        return next;
      });
    },
    [persistCollapsedSets]
  );

  const toggleTierSets = useCallback(
    (keys: string[], currentlyAllCollapsed: boolean) => {
      setCollapsedTopicSets((prev) => {
        const next = new Set(prev);
        for (const k of keys) {
          if (currentlyAllCollapsed) next.delete(k);
          else next.add(k);
        }
        persistCollapsedSets(next);
        return next;
      });
    },
    [persistCollapsedSets]
  );

  const toggleAllTopicSets = useCallback(() => {
    toggleTierSets(collapsibleTopicKeys, allSetsCollapsed);
  }, [toggleTierSets, collapsibleTopicKeys, allSetsCollapsed]);

  // Chronological Year -> Unit organization for normal mode (single-pass O(N) grouping)
  const chronologicalSections = useMemo(() => {
    if (isRepeatedMode) return null;

    const activeYears = filters.year === "all" ? visibleYears : [filters.year];
    const allowedYears = new Set(activeYears);

    // Single-pass O(N) grouping: year -> unit -> questions
    const grouped: Record<string, Record<number, Question[]>> = {};
    for (const q of filteredQuestions) {
      if (!allowedYears.has(q.year)) continue;
      if (!grouped[q.year]) grouped[q.year] = {};
      if (!grouped[q.year][q.unit]) grouped[q.year][q.unit] = [];
      grouped[q.year][q.unit].push(q);
    }

    const sections: {
      year: string;
      units: {
        unitNum: number;
        unitTitle: string;
        questions: Question[];
      }[];
    }[] = [];

    for (const y of activeYears) {
      const unitGroups = grouped[y];
      if (!unitGroups) continue;

      const unitList = Object.keys(unitGroups)
        .map(Number)
        .sort((a, b) => a - b)
        .map((uNum) => ({
          unitNum: uNum,
          unitTitle: unitTitles[String(uNum)] || `Unit ${uNum}`,
          questions: unitGroups[uNum],
        }));

      sections.push({
        year: y,
        units: unitList,
      });
    }

    return sections;
  }, [isRepeatedMode, filteredQuestions, filters.year, unitTitles, visibleYears]);

  const renderQuestionCard = (q: Question) => {
    const qRepeat = effectiveRepeatMap.get(q.id);
    return (
      <QuestionCard
        key={q.id}
        question={q}
        repeatYears={qRepeat?.repeatYears}
        repeatMultiplier={qRepeat?.multiplier}
        hasHiddenYears={hasHiddenYears}
        isOpen={openCards.has(q.id)}
        onToggleOpen={() => toggleCard(q.id)}
        isCompleted={completed.has(q.id)}
        onToggleComplete={() => toggleComplete(q.id)}
        isStarred={starred.has(q.id)}
        onToggleStar={() => toggleStar(q.id)}
        isLater={later.has(q.id)}
        onToggleLater={() => toggleLater(q.id)}
        personalNote={notes[q.id]}
        onOpenNotesEditor={() => setEditingQuestion(q)}
        hideDiagrams={diagramOverrides[q.id] ?? hideAllDiagrams}
        onToggleHideDiagrams={() => toggleQuestionDiagrams(q.id)}
      />
    );
  };

  return (
    <div className="space-y-6">
      {/* Header Row: Title (Left), Progress Ring & Year Pills (Right) */}
      <div className="flex w-full flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-center gap-2.5">
          <h1 className="font-heading text-lg sm:text-xl font-bold tracking-tight text-foreground">
            Checklist
            {subjectName && (
              <span className="sr-only">
                {" "}
                — {subjectName} Previous Year Questions &amp; Analysis
              </span>
            )}
          </h1>
        </div>

        <div className="flex items-center gap-2.5 max-w-full overflow-x-auto no-scrollbar pb-1 overscroll-x-contain sm:ml-auto shrink-0">
          <div className="flex items-center gap-1.5 shrink-0">
            <ProgressRing
              completed={completedCount}
              total={activeQuestionsCount}
              onClick={() =>
                setFilters((prev) => ({
                  ...prev,
                  status: prev.status === "incomplete" ? "all" : "incomplete",
                }))
              }
              isActiveFilter={filters.status === "incomplete"}
            />
            {completedCount > 0 && (
              <Button
                type="button"
                variant="ghost"
                size="sm"
                onClick={handleResetProgress}
                className="h-7 px-2 text-[11px] text-muted-foreground hover:text-destructive hover:bg-destructive/10 transition-colors shrink-0"
                title="Reset completed questions for this subject in your browser"
              >
                Reset Done
              </Button>
            )}
          </div>

          <YearPills
            years={years}
            counts={yearCounts}
            hiddenYears={hiddenYears}
            onToggleYear={handleToggleHiddenYear}
          />
        </div>
      </div>

      {/* Control Panel: 6 Dimensions + Search */}
      <ControlPanel
        filters={filters}
        setFilters={setFilters}
        matchCount={filteredQuestions.length}
        totalCount={isLaterFilter ? laterCount : activeQuestionsCount}
        allExpanded={allVisibleExpanded}
        onToggleExpandAll={handleToggleExpandAll}
        onResetFilters={handleResetFilters}
        availableYears={visibleYears}
        availableRepeatTiers={availableRepeatTiers}
        hideAllDiagrams={hideAllDiagrams}
        onToggleHideAllDiagrams={handleToggleHideAllDiagrams}
        hasDiagrams={hasAnyDiagrams}
      />

      {/* Zero Matches Empty State */}
      {filteredQuestions.length === 0 && (
        <div className="flex flex-col items-center justify-center rounded-2xl surface-card p-10 text-center">
          <p className="text-base font-semibold text-foreground">
            {visibleYears.length === 0
              ? "All exam years are hidden"
              : filters.status === "later"
              ? "No questions saved for later"
              : "No questions match your current filters"}
          </p>
          <p className="text-xs text-muted-foreground mt-1 max-w-sm">
            {visibleYears.length === 0
              ? "Click any year pill above to show its questions again, or reset filters."
              : filters.status === "later"
              ? "Questions you bookmark with the clock icon to study later will appear here."
              : "Try adjusting your search query or reset filter dimensions to view questions."}
          </p>
          <Button
            variant="secondary"
            size="sm"
            onClick={handleResetFilters}
            className="mt-4 text-xs"
          >
            {filters.status === "later" ? "View All Questions" : "Reset Filters"}
          </Button>
        </div>
      )}

      {/* Repeated Mode: Organized by Tier -> Unit -> Canonical Concept */}
      {isRepeatedMode && repeatedTierSections && (
        <div className="space-y-10">
          {collapsibleTopicKeys.length > 0 && (
            <div className="flex items-center justify-between gap-2 -mb-4">
              <span className="font-heading text-xs text-muted-foreground">
                {collapsibleTopicKeys.length} repeated{" "}
                {collapsibleTopicKeys.length === 1 ? "set" : "sets"}
              </span>
              <Button
                type="button"
                variant="secondary"
                size="sm"
                onClick={toggleAllTopicSets}
                className="font-heading h-8 gap-1.5 rounded-lg px-2.5 text-xs font-medium text-foreground hover:bg-secondary/80"
              >
                {allSetsCollapsed ? (
                  <>
                    <ChevronsDownIcon className="h-3.5 w-3.5" />
                    <span>Expand All Sets</span>
                  </>
                ) : (
                  <>
                    <ChevronsUpIcon className="h-3.5 w-3.5" />
                    <span>Collapse All Sets</span>
                  </>
                )}
              </Button>
            </div>
          )}

          {repeatedTierSections.map((tier) => {
            const tierQuestionCount = tier.units.reduce(
              (acc, u) =>
                acc + u.topics.reduce((tAcc, t) => tAcc + t.questions.length, 0),
              0
            );
            const tierCollapsibleKeys = tier.units.flatMap((u) =>
              u.topics.filter((t) => t.questions.length > 1).map((t) => t.topicKey)
            );
            const tierAllCollapsed =
              tierCollapsibleKeys.length > 0 &&
              tierCollapsibleKeys.every((k) => collapsedTopicSets.has(k));

            return (
              <div key={tier.tierMultiplier} className="space-y-6">
                {/* Tier Header */}
                <div className="flex items-center justify-between gap-2 pb-2 border-b border-border/40">
                  <div className="flex items-center gap-2">
                    <Badge
                      variant={tier.badgeVariant}
                      className="text-xs font-bold px-2.5 py-0.5"
                    >
                      {tier.tierMultiplier}
                    </Badge>
                    <span className="text-xs text-muted-foreground">
                      {tierQuestionCount} questions
                    </span>
                  </div>

                  {tierCollapsibleKeys.length > 0 && (
                    <Button
                      type="button"
                      variant="ghost"
                      size="sm"
                      onClick={() =>
                        toggleTierSets(tierCollapsibleKeys, tierAllCollapsed)
                      }
                      className="font-heading h-7 gap-1 rounded-md px-2 text-xs text-muted-foreground hover:text-foreground hover:bg-secondary/70"
                    >
                      {tierAllCollapsed ? (
                        <>
                          <ChevronsDownIcon className="h-3.5 w-3.5" />
                          <span>Expand sets</span>
                        </>
                      ) : (
                        <>
                          <ChevronsUpIcon className="h-3.5 w-3.5" />
                          <span>Collapse sets</span>
                        </>
                      )}
                    </Button>
                  )}
                </div>

                {/* Units within Tier */}
                {tier.units.map((u) => (
                  <div key={u.unitNum} className="space-y-4 pl-1 sm:pl-3">
                    <div className="flex items-center gap-2">
                      <span className="text-xs font-bold uppercase tracking-wider text-muted-foreground">
                        Unit {u.unitNum} &bull; {u.unitTitle}
                      </span>
                    </div>

                    {/* Topics within Unit */}
                    {u.topics.map((t) => {
                      const isCollapsible = t.questions.length > 1;
                      const isSetCollapsed =
                        isCollapsible && collapsedTopicSets.has(t.topicKey);
                      const collapsedYears = isSetCollapsed
                        ? Array.from(new Set(t.questions.map((q) => String(q.year))))
                        : [];

                      return (
                        <div
                          key={t.topicKey}
                          className={cn(isSetCollapsed ? "pt-1" : "space-y-3 pt-2")}
                        >
                          <Button
                            type="button"
                            variant="ghost"
                            onClick={() =>
                              isCollapsible && toggleTopicSet(t.topicKey)
                            }
                            aria-expanded={!isSetCollapsed}
                            className={cn(
                              "h-auto w-full justify-start gap-2 rounded-xl text-left text-sm font-semibold text-foreground/90 font-heading whitespace-normal transition-colors",
                              isCollapsible
                                ? isSetCollapsed
                                  ? "cursor-pointer surface-card-interactive px-3.5 py-2.5"
                                  : "cursor-pointer px-2 py-1.5 -ml-2 hover:bg-secondary/60 hover:text-foreground"
                                : "px-2 py-1.5 -ml-2 cursor-default hover:bg-transparent pointer-events-none"
                            )}
                            title={
                              isCollapsible
                                ? isSetCollapsed
                                  ? `Expand all ${t.questions.length} questions in "${t.title}"`
                                  : `Collapse "${t.title}"`
                                : undefined
                            }
                          >
                            <span className="h-1.5 w-1.5 rounded-full bg-primary shrink-0" />
                            <span className="flex-1 leading-snug">{t.title}</span>
                            {isCollapsible && (
                              <span className="inline-flex flex-wrap items-center justify-end gap-1.5 shrink-0 text-xs font-medium text-muted-foreground">
                                {isSetCollapsed && (
                                  <span className="hidden sm:inline-flex items-center gap-1">
                                    {collapsedYears.map((yr) => (
                                      <Badge
                                        key={yr}
                                        variant={getYearBadgeVariant(yr)}
                                        className="px-1.5 py-0 text-[10px] font-medium"
                                      >
                                        {yr}
                                      </Badge>
                                    ))}
                                  </span>
                                )}
                                <Badge
                                  variant="subtle"
                                  className="px-1.5 py-0 text-[11px] tabular-nums"
                                >
                                  {isSetCollapsed
                                    ? `${t.questions.length} collapsed`
                                    : t.questions.length}
                                </Badge>
                                {isSetCollapsed ? (
                                  <ChevronRightIcon className="h-3.5 w-3.5" />
                                ) : (
                                  <ChevronDownIcon className="h-3.5 w-3.5" />
                                )}
                              </span>
                            )}
                          </Button>

                          {!isSetCollapsed && (
                            <div className="space-y-2.5">
                              {t.questions.map(renderQuestionCard)}
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>
                ))}
              </div>
            );
          })}
        </div>
      )}

      {/* Normal Mode: Chronological Year -> Unit */}
      {!isRepeatedMode && chronologicalSections && (
        <div className="space-y-10">
          {chronologicalSections.map((sec) => (
            <div key={sec.year} id={`year-section-${sec.year}`} className="space-y-6">
              {/* Year Section Divider */}
              <div className="flex items-center justify-between pb-1.5 pt-2 border-b border-border/30">
                <div className="flex items-center gap-2.5">
                  <Badge
                    variant={getYearBadgeVariant(sec.year)}
                    className="text-xs px-2.5 py-0.5 font-bold"
                  >
                    {sec.year}
                  </Badge>
                  <h2 className="font-heading text-base sm:text-lg font-semibold tracking-tight text-foreground">
                    {sec.year.toLowerCase() === "practice"
                      ? "Practice & Example Questions"
                      : "Examination Paper"}
                  </h2>
                  <Badge variant="subtle" className="text-xs tabular-nums text-muted-foreground font-medium">
                    {yearCounts[sec.year]?.done || 0}/{yearCounts[sec.year]?.total || 0} Done
                  </Badge>
                </div>
              </div>

              {/* Units within Year */}
              {sec.units.map((u) => (
                <div key={u.unitNum} className="space-y-3">
                  <div className="flex items-center gap-2">
                    <Badge variant="subtle" className="text-xs font-semibold">
                      Unit {u.unitNum}
                    </Badge>
                    <span className="text-xs font-medium text-muted-foreground">
                      {u.unitTitle}
                    </span>
                  </div>

                  <div className="space-y-2.5">
                    {u.questions.map(renderQuestionCard)}
                  </div>
                </div>
              ))}
            </div>
          ))}
        </div>
      )}

      {/* Personal Notes Editor Modal (Mounted only when active) */}
      {editingQuestion && (
        <PersonalNotesEditor
          question={editingQuestion}
          isOpen={true}
          onClose={() => setEditingQuestion(null)}
          onSave={handleSaveNote}
          initialNote={notes[editingQuestion.id] || ""}
        />
      )}
    </div>
  );
}
