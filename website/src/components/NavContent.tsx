"use client";

import { Download } from 'lucide-react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

import { getSectionColors } from '@/constants/colors';
import { GITHUB_REPO_URL, PAPERS_CSV_URL, PREVIOUS_REVIEWS } from '@/constants/app';
import { cn } from '@/lib/utils';

interface SectionInfo {
  id: string;
  name: string;
}

interface NavContentProps {
  onNavigate?: () => void;
  className?: string;
  sections?: SectionInfo[];
}

export default function NavContent({
  onNavigate,
  className,
  sections = [],
}: NavContentProps) {
  const pathname = usePathname();
  // Check if current path is within a section
  const currentSection = sections.find((s) => pathname?.split('/')[1] === s.id);

  return (
    <div className={cn("py-2 font-sans h-full flex flex-col", className)}>
      <div className="space-y-6 px-3 flex flex-col items-center text-center flex-1">
        {/* Main Views */}
        <div className="space-y-3">
          <div className="flex flex-wrap gap-x-2.5 gap-y-1.5 justify-center text-slate-700 mb-6">
            <Link
              href="/overview"
              className="hover:text-blue-600 font-semibold text-base transition-colors"
              onClick={onNavigate}
            >
              overview
            </Link>
            <span className="text-slate-300 font-bold">·</span>
            <Link
              href="/table"
              className="hover:text-blue-600 font-semibold text-base transition-colors"
              onClick={onNavigate}
            >
              table
            </Link>
            <span className="text-slate-300 font-bold">·</span>
            <Link
              href="/similarity"
              className="hover:text-blue-600 font-semibold text-base transition-colors"
              onClick={onNavigate}
            >
              clusters
            </Link>
          </div>

          <div className="flex flex-col items-center gap-2">
            <span className="text-xs text-slate-500 font-bold uppercase tracking-widest">
              classify by:
            </span>
            <div className="flex flex-wrap gap-x-2.5 gap-y-1.5 justify-center text-slate-700">
              <Link
                href="/target-cases"
                className="hover:text-blue-600 font-semibold text-sm transition-colors"
                onClick={onNavigate}
              >
                target cases
              </Link>
              <span className="text-slate-300 font-bold">·</span>
              <Link
                href="/broad-approaches"
                className="hover:text-blue-600 font-semibold text-sm transition-colors"
                onClick={onNavigate}
              >
                approaches
              </Link>
            </div>
          </div>
        </div>
        {/* Internal Pages */}
        <div className="flex flex-wrap gap-x-2.5 gap-y-1.5 justify-center text-slate-700 text-sm">
          <Link
            href="/editorial"
            className="text-blue-600 font-semibold transition-colors"
            onClick={onNavigate}
          >
            2026 in brief
          </Link>
          <span className="text-slate-300 font-bold">·</span>
          <Link
            href="/about"
            className="text-blue-600 font-semibold transition-colors"
            onClick={onNavigate}
          >
            About
          </Link>
          <span className="text-slate-300 font-bold">·</span>
          <Link
            href="/methodology"
            className="text-blue-600 font-semibold transition-colors"
            onClick={onNavigate}
          >
            Methods
          </Link>
          <span className="text-slate-300 font-bold">·</span>
          <Link
            href="/inactive"
            className="text-blue-600 font-semibold transition-colors"
            onClick={onNavigate}
          >
            Inactive
          </Link>
          <span className="text-slate-300 font-bold">·</span>
          <a
            href={GITHUB_REPO_URL}
            target="_blank"
            rel="noopener noreferrer"
            className="flex items-center gap-1.5 text-blue-600 font-semibold transition-colors"
            onClick={onNavigate}
          >
            Code & data
          </a>
        </div>

        <a
          href={PAPERS_CSV_URL}
          download
          className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-slate-800 text-white text-sm font-semibold hover:bg-slate-700 transition-colors"
          title="Every paper and post in the review, with its link, authors, date, sub-agenda and summary"
          onClick={onNavigate}
        >
          <Download className="w-4 h-4" />
          Download all papers (CSV)
        </a>

        {/* Categories (Sections) - Dot Navigation */}
        {sections.length > 0 && (
          <div className="pt-6 pb-8 border-t-2 border-slate-200 w-full">
            <div className="space-y-1.5 flex flex-col">
              {sections.map((s) => {
                const colors = getSectionColors(s.id);
                const isActive = currentSection?.id === s.id;

                return (
                  <Link
                    key={s.id}
                    href={`/${s.id}`}
                    className={cn(
                      "flex items-center gap-3 px-4 py-2.5 rounded-lg transition-all group bg-white/80 hover:bg-white",
                      isActive ? "ring-2 ring-offset-1 ring-slate-300" : "hover:ring-1 hover:ring-slate-200"
                    )}
                    onClick={onNavigate}
                  >
                    <span
                      className={cn(
                        "rounded-full flex-shrink-0 transition-all",
                        isActive ? "w-4 h-4" : "w-3 h-3",
                        colors.dot
                      )}
                    />
                    <span className="text-sm text-left font-display font-bold text-slate-700">
                      {s.name}
                    </span>
                  </Link>
                );
              })}
            </div>
          </div>
        )}

        {/* Previous editions */}
        <div className="pb-8 flex flex-col items-center gap-2">
          <span className="text-xs text-slate-500 font-bold uppercase tracking-widest">
            past editions:
          </span>
          <div className="flex flex-wrap gap-x-2.5 gap-y-1.5 justify-center text-sm">
            {PREVIOUS_REVIEWS.map((r, i) => (
              <span key={r.year} className="flex items-center gap-x-2.5">
                {i > 0 && <span className="text-slate-300 font-bold">·</span>}
                <a
                  href={r.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-blue-600 font-semibold transition-colors hover:text-blue-800"
                  onClick={onNavigate}
                >
                  {r.year}
                </a>
              </span>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
