"use client";

import React, { useState, useEffect } from "react";
import dynamic from "next/dynamic";
import { Header } from "@/components/header";
import { ChecklistView } from "@/components/checklist/checklist-view";
import { MobileNav } from "@/components/common/mobile-nav";
import { VisitorCounter } from "@/components/common/visitor-counter";
import { toast } from "@/components/ui/sonner";
import {
  ChecklistSkeleton,
  FormulasSkeleton,
  TimetableSkeleton,
  NotesSkeleton,
} from "@/components/skeletons";

// Statically import only the default subject questions, subject meta, clusters, and subjects registry
import rawQuestions from "@/data/questions.json";
import rawSubject from "@/data/subject.json";
import rawSubjects from "@/data/subjects.json";
import rawClusters from "@/data/canonical.json";
import rawFormulas from "@/data/formulas.json";

import {
  Question,
  TopicCluster,
  MasterFormula,
  FormulaPlaybook,
  SubjectMeta,
  SubjectOption,
} from "@/types";
import { STORAGE_KEYS } from "@/lib/constants";

// Lazy-loaded views to reduce initial bundle and execution overhead
const FormulasView = dynamic(
  () =>
    import("@/components/formulas/formulas-view").then(
      (mod) => mod.FormulasView
    ),
  {
    loading: () => <FormulasSkeleton />,
  }
);

const TimetableView = dynamic(
  () =>
    import("@/components/timetable/timetable-view").then(
      (mod) => mod.TimetableView
    ),
  {
    loading: () => <TimetableSkeleton />,
  }
);

const NotesArchiveView = dynamic(
  () =>
    import("@/components/notes/notes-archive-view").then(
      (mod) => mod.NotesArchiveView
    ),
  {
    loading: () => <NotesSkeleton />,
  }
);

interface SubjectDataset {
  subject: SubjectMeta;
  questions: Question[];
  clusters?: TopicCluster[];
  formulas?: MasterFormula[];
  formulaPlaybooks?: FormulaPlaybook[];
}

const GEOTECH_DATASET: SubjectDataset = {
  subject: rawSubject as SubjectMeta,
  questions: rawQuestions as Question[],
  clusters: rawClusters as TopicCluster[],
  formulas: rawFormulas as MasterFormula[],
};

// In-memory cache for loaded subject datasets to avoid re-fetching
const loadedSubjectsCache: Record<string, SubjectDataset> = {
  "geotech-2": GEOTECH_DATASET,
};

async function fetchSubjectDataset(subjectId: string): Promise<SubjectDataset | null> {
  if (loadedSubjectsCache[subjectId]) {
    return loadedSubjectsCache[subjectId];
  }

  if (subjectId === "dhs") {
    const [sub, q, f, c, p] = await Promise.all([
      import("@/data/dhs_subject.json"),
      import("@/data/dhs_questions.json"),
      import("@/data/dhs_formulas.json"),
      import("@/data/dhs_canonical.json"),
      import("@/data/dhs_formula_playbooks.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
      formulaPlaybooks: p.default as unknown as FormulaPlaybook[],
    };
    loadedSubjectsCache["dhs"] = dataset;
    return dataset;
  }

  if (subjectId === "rcc") {
    const [sub, q, f, c, p] = await Promise.all([
      import("@/data/rcc_subject.json"),
      import("@/data/rcc_questions.json"),
      import("@/data/rcc_formulas.json"),
      import("@/data/rcc_canonical.json"),
      import("@/data/rcc_formula_playbooks.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
      formulaPlaybooks: p.default as unknown as FormulaPlaybook[],
    };
    loadedSubjectsCache["rcc"] = dataset;
    return dataset;
  }

  if (subjectId === "sa-2") {
    const [sub, q, f, c] = await Promise.all([
      import("@/data/sa_2_subject.json"),
      import("@/data/sa_2_questions.json"),
      import("@/data/sa_2_formulas.json"),
      import("@/data/sa_2_canonical.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
    };
    loadedSubjectsCache["sa-2"] = dataset;
    return dataset;
  }

  if (subjectId === "sa-1") {
    const [sub, q, f, c, p] = await Promise.all([
      import("@/data/sa_1_subject.json"),
      import("@/data/sa_1_questions.json"),
      import("@/data/sa_1_formulas.json"),
      import("@/data/sa_1_canonical.json"),
      import("@/data/sa_1_formula_playbooks.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
      formulaPlaybooks: p.default as unknown as FormulaPlaybook[],
    };
    loadedSubjectsCache["sa-1"] = dataset;
    return dataset;
  }

  if (subjectId === "geotech-1") {
    const [sub, q, f, c, p] = await Promise.all([
      import("@/data/geotech_1_subject.json"),
      import("@/data/geotech_1_questions.json"),
      import("@/data/geotech_1_formulas.json"),
      import("@/data/geotech_1_canonical.json"),
      import("@/data/geotech_1_formula_playbooks.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
      formulaPlaybooks: p.default as unknown as FormulaPlaybook[],
    };
    loadedSubjectsCache["geotech-1"] = dataset;
    return dataset;
  }

  if (subjectId === "water") {
    const [sub, q, f, c, p] = await Promise.all([
      import("@/data/water_subject.json"),
      import("@/data/water_questions.json"),
      import("@/data/water_formulas.json"),
      import("@/data/water_canonical.json"),
      import("@/data/water_formula_playbooks.json"),
    ]);
    const dataset: SubjectDataset = {
      subject: sub.default as SubjectMeta,
      questions: q.default as unknown as Question[],
      formulas: f.default as MasterFormula[],
      clusters: c.default as unknown as TopicCluster[],
      formulaPlaybooks: p.default as unknown as FormulaPlaybook[],
    };
    loadedSubjectsCache["water"] = dataset;
    return dataset;
  }

  return null;
}

const STORAGE_KEY_ACTIVE_VIEW = STORAGE_KEYS.ACTIVE_VIEW;
const STORAGE_KEY_ACTIVE_SUBJECT = STORAGE_KEYS.ACTIVE_SUBJECT;

export default function Home() {
  const [selectedSubjectId, setSelectedSubjectId] = useState<string>("geotech-2");
  const [activeTab, setActiveTab] = useState<
    "checklist" | "formulas" | "timetable" | "notes"
  >("checklist");
  const [notesCount, setNotesCount] = useState(0);
  const [subjectDatasets, setSubjectDatasets] = useState<Record<string, SubjectDataset>>(loadedSubjectsCache);
  const [isSwitchingSubject, setIsSwitchingSubject] = useState(false);

  // Sync saved subject and view tab after client mount to eliminate SSR hydration mismatches
  useEffect(() => {
    try {
      const savedSubject = localStorage.getItem(STORAGE_KEY_ACTIVE_SUBJECT);
      const isVisibleSubject =
        !!savedSubject &&
        (rawSubjects as SubjectOption[]).some((s) => s.id === savedSubject);
      if (savedSubject && savedSubject !== "geotech-2" && isVisibleSubject) {
        fetchSubjectDataset(savedSubject).then((data) => {
          if (data) {
            setSubjectDatasets((prev) => ({ ...prev, [savedSubject]: data }));
            setSelectedSubjectId(savedSubject);
          }
        });
      }

      const savedTab = localStorage.getItem(STORAGE_KEY_ACTIVE_VIEW);
      if (
        savedTab === "checklist" ||
        savedTab === "formulas" ||
        savedTab === "timetable" ||
        savedTab === "notes"
      ) {
        setActiveTab(savedTab);
      }
    } catch (e) {
      console.warn("Failed to read localStorage:", e);
    }
  }, []);

  // Persist selected subject
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_ACTIVE_SUBJECT, selectedSubjectId);
    } catch (e) {
      console.warn("Failed to save active subject:", e);
    }
  }, [selectedSubjectId]);

  // Persist active view tab
  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY_ACTIVE_VIEW, activeTab);
    } catch (e) {
      console.warn("Failed to save active view:", e);
    }
  }, [activeTab]);

  const activeDataset =
    subjectDatasets[selectedSubjectId] || GEOTECH_DATASET;
  const currentSubject = activeDataset.subject;
  const currentQuestions = activeDataset.questions;
  const currentClusters = activeDataset.clusters;
  const currentFormulas = activeDataset.formulas;
  const currentPlaybooks = activeDataset.formulaPlaybooks;
  const storagePrefix = currentSubject.storage_prefix || selectedSubjectId;

  const handleSelectSubject = async (subjectId: string) => {
    if (subjectId === selectedSubjectId) return;

    if (subjectDatasets[subjectId]) {
      setSelectedSubjectId(subjectId);
      return;
    }

    setIsSwitchingSubject(true);
    try {
      const data = await fetchSubjectDataset(subjectId);
      if (data) {
        setSubjectDatasets((prev) => ({ ...prev, [subjectId]: data }));
        setSelectedSubjectId(subjectId);
      }
    } catch (e) {
      console.error("Failed to load subject dataset:", e);
      toast.error("Failed to load subject dataset");
    } finally {
      setIsSwitchingSubject(false);
    }
  };

  return (
    <div className="flex min-h-screen flex-col bg-background">
      <Header
        activeTab={activeTab}
        setActiveTab={setActiveTab}
        selectedSubjectId={selectedSubjectId}
        onSelectSubject={handleSelectSubject}
        subjects={rawSubjects as SubjectOption[]}
        subjectName={currentSubject.name}
        notesCount={notesCount}
      />

      <main className="container flex-1 py-4 sm:py-6 md:py-8 pb-24 md:pb-8">
        {isSwitchingSubject ? (
          activeTab === "formulas" ? (
            <FormulasSkeleton />
          ) : activeTab === "timetable" ? (
            <TimetableSkeleton />
          ) : activeTab === "notes" ? (
            <NotesSkeleton />
          ) : (
            <ChecklistSkeleton />
          )
        ) : (
          <>
            {activeTab === "checklist" && (
              <ChecklistView
                key={selectedSubjectId}
                questions={currentQuestions}
                clusters={currentClusters}
                unitTitles={currentSubject.unit_titles}
                subjectName={currentSubject.name}
                storagePrefix={storagePrefix}
                onNotesCountChange={setNotesCount}
              />
            )}

            {activeTab === "formulas" && (
              <FormulasView
                key={selectedSubjectId}
                formulas={currentFormulas}
                playbooks={currentPlaybooks}
                unitTitles={currentSubject.unit_titles}
                storagePrefix={storagePrefix}
              />
            )}

            {activeTab === "timetable" && (
              <TimetableView />
            )}

            {activeTab === "notes" && (
              <NotesArchiveView
                key={selectedSubjectId}
                questions={currentQuestions}
                onOpenQuestion={() => {
                  setActiveTab("checklist");
                }}
              />
            )}
          </>
        )}
      </main>

      <footer className="py-6 pb-20 md:pb-8 text-center text-xs text-muted-foreground">
        <div className="container">
          <div className="flex flex-wrap items-center justify-center gap-x-2 gap-y-1.5 font-heading">
            <span>
              {currentSubject.name} ({currentSubject.code})
            </span>
            <span className="text-muted-foreground/40 select-none" aria-hidden="true">&bull;</span>
            <span className="inline-flex items-center">
              <span>Made with</span>
              <span className="heart-badge" aria-label="love">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  viewBox="0 0 24 24"
                  fill="currentColor"
                  aria-hidden="true"
                >
                  <path d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z" />
                </svg>
              </span>
              <span>by</span>
              <a
                href="https://shrid.site"
                target="_blank"
                rel="noopener noreferrer"
                title="Visit shrid.site"
                className="ml-1 font-medium text-foreground no-underline transition-colors hover:underline underline-offset-4"
              >
                Shrid Mishra
              </a>
            </span>
            <VisitorCounter />
          </div>
        </div>
      </footer>

      <MobileNav
        activeTab={activeTab}
        setActiveTab={setActiveTab}
      />
    </div>
  );
}
