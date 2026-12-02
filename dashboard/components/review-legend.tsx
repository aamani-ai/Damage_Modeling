"use client";

// What the dashboard's words mean, up front: the catalogue's status table (read from CATALOGUE.md by the build), the
// evidence tiers, the library's views and tile marks, what a subsystem row and the production and Hazard flags say,
// and the method's units. A page names the groups that can apply; once the page has rendered, an entry stays only if
// its word appears on the page (the drawn tile marks always stay where asked for). Every word comes from the build.
import { useEffect, useRef, useState } from "react";
import type { Legend, LegendItem } from "@/lib/types";
import { useUrlParam } from "@/lib/url-state";
import { FileLink, ToggleArrow, TOGGLE_CLASS } from "./ui";

export type LegendGroup = "status" | "evidence" | "lenses" | "team" | "marks" | "value" | "subsystem" | "production" | "hazard_use" | "units";

const SWATCH: Record<string, string> = {
  live: "border-border bg-[var(--tile-live)]",
  proposal: "border-border bg-[var(--tile-proposal)]",
  reused: "border-dashed border-[var(--tile-reused-border)] bg-[var(--tile-live)]",
  gap: "border-border bg-[var(--tile-gap)]",
  team_white: "border-[#B8C1BC] bg-white",
  team_yellow: "border-[var(--team-yellow)] bg-[var(--team-yellow)]",
  team_green: "border-[var(--team-green)] bg-[var(--team-green)]",
  team_green_condition: "border-[var(--team-green)] bg-[var(--team-green)]",
  team_red: "border-[var(--team-red)] bg-[var(--team-red)]",
  team_gray: "border-gray-200 bg-gray-200",
};
const TEAM_COLORS: LegendItem[] = [
  { key: "team_white", word: "White · not in review yet", meaning: "No team review is recorded for this curve or subsystem decision. A part with no curve stays white until a team logs a decision on it, which also covers parts the cell never mentions; the cell's Damage review does not count, because it graded the curves." },
  { key: "team_yellow", word: "Yellow · in review", meaning: "A review is open. The badge says which side it waits on: \u201cDamage accepted · Hazard review open\u201d, \u201cHazard accepted · Damage review open\u201d, \u201creopened \u00b7 new curve version\u201d (both teams had accepted an earlier version; the curve has since changed), \u201cone team entered\u201d, or \u201cDamage cell review only\u201d for a curve the cell review graded but no team has logged. A part with no curve that the cell decided on reads \u201cDamage: no direct damage \u00b7 Hazard not yet\u201d or \u201cDamage: no curve, withheld \u00b7 Hazard not yet\u201d, and the summary counts it as \u201cDamage decided\u201d. A part the cell named as damageable but nobody researched reads \u201cDamage: to do \u00b7 not researched\u201d and is counted as \u201cDamage to do\u201d. A cell-wide review does not mean each curve is agreed." },
  { key: "team_green", word: "Green · agreed", meaning: "Damage and Hazard have both accepted the curve, or the same decision about a part with no curve (no direct damage, or no curve and withheld)." },
  { key: "team_green_condition", word: "Green with ◆ · accepted with condition", meaning: "Damage and Hazard have both accepted it for screening only under a named condition (the condition is in the review log). It counts as agreed, including when only one team's acceptance carries the condition." },
  { key: "team_red", word: "Red · flagged", meaning: "At least one team currently marks it wrong or reports a problem (cannot tell whether it is usable); a posted fix does not clear the flag until that team accepts it." },
  { key: "team_gray", word: "Gray · not counted", meaning: "A supporting cost listed but excluded from the Team rollup: \u201cnot counted\u201d when its cost follows another part's modeled damage, \u201ccost unallocated · not counted\u201d when no curve in the cell carries it, so it is in no loss for that hazard." },
  { key: "damage_assessment", word: "Damage assessment", meaning: "Damage's screening conclusion for the whole tile, all its curves together: fine, conditional, not fine, or can't tell. Real-estate tiles show the conclusion for their own building type. It is not a decision on any single curve and does not itself mean the teams agreed." },
  { key: "open_subsystems", word: "Open subsystems", meaning: "Counted subsystems that are not fully agreed, including those in review, not started, or flagged. A subsystem is agreed only when every curve or subsystem decision in it is agreed." },
  { key: "model_coverage", word: "Model coverage", meaning: "A separate value split: priced, partly priced, assumed no direct damage, curve not used by Hazard, and not priced. Assumed no direct damage is a cell decision, not proof that damage cannot happen. Curve not used by Hazard means Damage has a curve but Hazard's model leaves it out, so it is not in Hazard's loss." },
  { key: "no_budget", word: "No value budget", meaning: "The asset has no subsystem value shares, so a curve coverage percentage cannot be calculated. This does not mean there is no curve." },
];

function Group({ title, items, swatches = false }: { title: string; items: LegendItem[]; swatches?: boolean }) {
  return (
    <div>
      <div className="text-[11px] font-semibold uppercase tracking-wide text-muted-foreground">{title}</div>
      <dl className="mt-0.5 space-y-0.5">
        {items.map((i) => (
          <div key={i.key} className="leading-snug">
            {/* a status is also a tile's shade: the swatch is that shade */}
            {swatches && SWATCH[i.key] ? <span aria-hidden className={`mr-1 inline-block h-2.5 w-4 rounded-[3px] border align-[-1px] ${SWATCH[i.key]}`} /> : null}
            <dt className="inline font-medium">{i.word}</dt> <dd className="inline text-muted-foreground">— {i.meaning}</dd>
          </div>
        ))}
      </dl>
    </div>
  );
}

// an entry's word as it may appear on a page: "Subsystem / component" is on the page as either half
const variants = (word: string) => word.toLowerCase().split(" / ").map((w) => w.replace(/^·\s*/, "").trim()).filter(Boolean);

const COLS = ["", "", "md:grid-cols-2", "md:grid-cols-3", "md:grid-cols-2 xl:grid-cols-4"];

export function ReviewLegend({ legend, sourceHref, open = false, groups, libraryLens = false }: { legend: Legend; sourceHref: string; open?: boolean; groups: LegendGroup[]; libraryLens?: boolean }) {
  const [lensParam] = useUrlParam("lens");
  const ref = useRef<HTMLDetailsElement>(null);
  const [pageText, setPageText] = useState<string | null>(null);
  const [isOpen, setIsOpen] = useState(open);
  useEffect(() => {
    // read the rendered page once it has rendered (a timer, which also runs in a background tab): its text, without
    // the legend's own
    const id = window.setTimeout(() => {
      const copy = (document.querySelector("main") ?? document.body).cloneNode(true) as HTMLElement;
      copy.querySelectorAll("[data-legend]").forEach((n) => n.remove());
      setPageText((copy.textContent ?? "").toLowerCase());
    }, 0);
    return () => window.clearTimeout(id);
  }, []);
  const keep = (items: LegendItem[]) => (pageText == null ? items : items.filter((i) => variants(i.word).some((v) => pageText.includes(v))));
  const all: Record<LegendGroup, { title: string; items: LegendItem[] }> = {
    // where the subsystem words are shown, their own "partial" says it for a subsystem
    status: { title: "A curve's status", items: groups.includes("subsystem") ? legend.status.filter((i) => i.key !== "partial") : legend.status },
    evidence: { title: "Where its numbers come from", items: legend.evidence },
    lenses: { title: "How a curve is described", items: legend.lenses },
    team: { title: "Team colors and value", items: TEAM_COLORS },
    marks: { title: "How a tile is drawn", items: legend.marks },
    subsystem: { title: "A subsystem", items: [...legend.coverage, ...legend.completeness] },
    production: { title: "Released for Hazard", items: legend.production },
    hazard_use: { title: "Used by Hazard", items: legend.hazard_use },
    units: { title: "The units", items: legend.units },
    value: { title: "Value covered", items: legend.value ?? [] },
  };
  const activeGroups = groups.filter((g) => g !== "team" || (libraryLens && (lensParam == null || lensParam === "team")));
  const shown = activeGroups.map((g) => (g === "marks" || g === "value" || g === "team" ? all[g] : { ...all[g], items: keep(all[g].items) })).filter((g) => g.items.length);
  return (
    <details ref={ref} data-legend open={open} onToggle={(e) => setIsOpen(e.currentTarget.open)} className="rounded-lg border border-border bg-card">
      <summary className={`${TOGGLE_CLASS} flex list-none px-3 py-2 [&::-webkit-details-marker]:hidden`}>
        <ToggleArrow open={isOpen} />What the words mean <span className="font-normal normal-case tracking-normal text-muted-foreground">· {shown.map((g) => g.title.toLowerCase()).join(" · ")}</span>
      </summary>
      {/* one equal column per group shown, up to four */}
      <div className={`grid gap-3 border-t border-border px-3 py-2.5 text-[12px] ${COLS[Math.min(shown.length, 4)]}`}>
        {shown.map((g) => <Group key={g.title} title={g.title} items={g.items} swatches={g.title === all.status.title || g.title === all.team.title} />)}
        <p className="text-[11.5px] text-muted-foreground col-span-full">
          The catalogue&apos;s own definitions, in its terms: <FileLink href={sourceHref}>{legend.source}</FileLink>
          {groups.includes("units") ? <>{" · "}units as the method defines them: <FileLink href={sourceHref.replace(legend.source, legend.units_source)}>{legend.units_source.split("/").slice(-1)[0]}</FileLink></> : null}
        </p>
      </div>
    </details>
  );
}
