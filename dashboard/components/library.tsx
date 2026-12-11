"use client";

// The library (G14, DCD-D26): one row per asset type, grouped under the Digital Twin's categories (DCD-D20); real
// estate has one row per type, each tile opening the shared real-estate cell at that type's building. A tile says
// what exists and how sure we are in words (G16, DCD-D28): one word, the weaker half's — both halves on hover. One
// lens at a time in the URL; arrow keys move between tiles.
import Link from "next/link";
import { Fragment, useRef, useState } from "react";
import { fmtPct } from "@/lib/format";
import { useUrlParam } from "@/lib/url-state";
import type { LibraryTile, ManifestV3, NoCurveNoteData, TeamCell, TeamColor, ValueSplit } from "@/lib/types";
import { InfoHint } from "./ui";
import { Drawer } from "./drawer";
import { SHOW_FIELD_REPORTS } from "@/lib/features";
import teamReview from "@/data/team_review.json";

const LENS_LABEL: Record<string, string> = { evidence: "Status / Evidence", occurrence: "Field reports", value: "Value covered", review: "Read by", team: "Team view" };
const TEAM_WORD: Record<TeamColor, string> = { white: "not in review yet", yellow: "in review", green: "agreed", red: "flagged", not_counted: "not counted" };
// green reached only because both teams accepted with a condition (JL, 1 Dec): the same green, with this marker
export const CONDITION_MARK = "◆";
const CONDITION_WORD = "accepted with condition";
const DAMAGE_STATUS: Record<TeamCell["rows"][number]["damage_call"], string> = {
  has_curve: "O",
  possible_no_curve: "O",
  no_direct_damage: "X",
  not_damage_unit: "N/A",
  unknown: "Unknown",
  partly_covered: "O",
  cost_follows: "Cost included",
  cost_unallocated: "Cost unallocated",
};
const DAMAGE_EXPLANATION: Record<TeamCell["rows"][number]["damage_call"], string> = {
  has_curve: "Physical damage is possible under this hazard and a curve models it.",
  possible_no_curve: "Physical damage is possible under this hazard, but this row has no curve.",
  no_direct_damage: "The cell assumes no direct damage under this hazard; this is an assumption, not proof of immunity.",
  not_damage_unit: "This row is not treated as a physical damage unit.",
  unknown: "The dashboard has not established the cell's damage treatment for this row.",
  partly_covered: "Physical damage is possible; another curve models part of this row's value.",
  cost_follows: "The model adds this support cost once, in step with damage modeled for other parts. Fieldwork itself is not treated as a part that breaks.",
  cost_unallocated: "The cell identifies a support cost, but the model does not yet add it to priced loss. Fieldwork itself is not treated as a part that breaks.",
};
const CURVE_STATUS: Record<TeamCell["rows"][number]["damage_call"], string> = {
  has_curve: "A curve models possible damage for this row",
  possible_no_curve: "No curve for this row",
  no_direct_damage: "No curve; the cell assumes no direct damage",
  not_damage_unit: "No curve; this is not a damage unit",
  unknown: "No curve; damage has not been determined",
  partly_covered: "No curve of its own; some value is modeled by another curve",
  cost_follows: "No curve of its own; this support cost is included with other modeled damage",
  cost_unallocated: "No curve of its own; this support cost is not yet included in priced loss",
};
type TeamRow = TeamCell["rows"][number];
type ReviewDetails = { reviewer?: string; review_type?: string; condition?: string; discussion?: string; note?: string; next_action?: string; source?: string; model_pin?: string };
type ReviewEvent = ReviewDetails & { cell: string; kind: "curve" | "call"; id: string; event: string; team: string; date: string; call?: string };
const CALL_WORD: Record<string, string> = { no_direct_damage: "no direct damage", withheld: "no curve, withheld" };
type ReviewOverride = ReviewDetails & { cell: string; kind: "curve"; id: string; status: "in_review"; date: string };
type LogEntry = { id: string; date: string; actor: string; team?: string; cellWide?: "green" | "yellow" | "red" | "grey"; action: string; reviewType?: string; condition?: string; discussion?: string; nextAction?: string; source?: string; sourceUrl?: string; modelPin?: string };
type ReviewSelection = { key: string; label: string; color: TeamColor; condition?: boolean; waiting?: string | null; entries: LogEntry[]; showCurveId: boolean; curveCount?: number };
const REVIEW_LOG = teamReview as { events: ReviewEvent[]; status_overrides: ReviewOverride[] };
const REVIEW_ACTION: Record<string, string> = { accepted: "accepted", accepted_with_condition: "accepted with condition", wrong: "flagged", review_started: "started review", question: "asked a question", problem: "reported a problem", fix_posted: "posted a fix", to_do: "marked to do (not researched)" };
// which review an event came from, when the log entry does not say: 19 Nov and 30 Nov were different reviews
function reviewFrom(event: ReviewEvent): string | undefined {
  // a cell declaration is what the cell's own files said when that version was released; nobody reviewed the part
  if (event.review_type === "Cell declaration") return "From the cell's own files, written when this version was released (not a review)";
  if (event.review_type) return event.review_type;
  const source = event.source ?? "";
  if (source.includes("2026-11-19_curve_status_matrix")) return "19 Nov status matrix: the Damage team's verdict from the 12 Nov review (v5: sources checked, curve challenged, Hazard's code read)";
  if (source.includes("11/19 Damage Curve Review Meeting")) return "19 Nov review meeting (Damage and Hazard)";
  if (source.includes("2026-11-19_hazard_team_actions")) return "19 Nov meeting: sent to Hazard";
  if (source.startsWith("curve_reviews/")) return "30 Nov evidence-completeness review: searched for evidence the cell missed and tested the curve against real cases";
  if (source.startsWith("24 Nov hail")) return "24 Nov hail × solar review";
  return undefined;
}
// the 19 Nov matrix entries open with their own label; the review line above now says it
const plainDiscussion = (text?: string) => text?.replace(/^19 Nov status matrix \([^)]*\):\s*/, "");
const TEAM_ORDER: Record<string, number> = { Damage: 0, Hazard: 1 };
function reviewEntries(cell: string, row: TeamRow, curveId?: string): LogEntry[] {
  const ids = curveId ? [curveId] : row.curves.length ? row.curves.map((curve) => curve.id) : [row.key];
  const kind = row.curves.length ? "curve" : "call";
  const events = REVIEW_LOG.events.filter((event) => event.cell === cell && event.kind === kind && ids.includes(event.id))
    .map((event) => ({ id: event.id, date: event.date, actor: event.reviewer ? `${event.reviewer} · ${event.team}` : event.team,
      // a part with no curve is decided on, not accepted: there is no curve to accept
      action: (event.call && event.event === "accepted" ? "decided" : REVIEW_ACTION[event.event] ?? event.event) + (event.call && CALL_WORD[event.call] && event.event !== "to_do" ? ` · ${CALL_WORD[event.call]}` : ""), reviewType: reviewFrom(event), condition: event.condition, discussion: plainDiscussion(event.discussion ?? event.note), modelPin: event.model_pin, team: event.team,
      nextAction: event.next_action, source: event.source, sourceUrl: event.source?.startsWith("https://") ? event.source : undefined }));
  const overrides = REVIEW_LOG.status_overrides.filter((item) => item.cell === cell && item.kind === kind && ids.includes(item.id))
    .map((item) => ({ id: item.id, date: item.date, actor: item.reviewer ?? "Owner", action: "reopened for review",
      reviewType: item.review_type, discussion: item.discussion ?? item.note ?? (item.source?.startsWith("https://") ? undefined : item.source), modelPin: item.model_pin,
      nextAction: item.next_action, source: item.source, sourceUrl: item.source?.startsWith("https://") ? item.source : undefined }));
  // newest first; on the same day Damage's verdict comes before the ask to Hazard that followed it,
  // and otherwise entries keep the log's order, the later one shown as newer (it also sets the colour)
  const rank = (entry: LogEntry) => TEAM_ORDER[entry.team ?? ""] ?? 0;
  return [...events, ...overrides].map((entry, order) => ({ entry, order }))
    .sort((a, b) => b.entry.date.localeCompare(a.entry.date) || rank(b.entry) - rank(a.entry) || b.order - a.order)
    .map(({ entry }) => entry);
}
function groupReviewEntries(entries: LogEntry[], showCurveId: boolean): (LogEntry & { ids: string[] })[] {
  const grouped: (LogEntry & { ids: string[] })[] = [];
  const byDecision = new Map<string, LogEntry & { ids: string[] }>();
  for (const entry of entries) {
    const key = JSON.stringify([entry.date, entry.actor, entry.action, entry.reviewType, entry.condition,
      entry.discussion, entry.nextAction, entry.sourceUrl, entry.modelPin]);
    const match = showCurveId ? byDecision.get(key) : undefined;
    if (match) {
      if (!match.ids.includes(entry.id)) match.ids.push(entry.id);
    } else {
      const group = { ...entry, ids: [entry.id] };
      grouped.push(group);
      if (showCurveId) byDecision.set(key, group);
    }
  }
  return grouped;
}
function ReviewLog({ id, label, entries, showCurveId, curveCount, repo, commit }: { id: string; label: string; entries: LogEntry[]; showCurveId: boolean; curveCount?: number; repo?: string; commit?: string }) {
  const grouped = groupReviewEntries(entries, showCurveId);
  return <div id={id} className="space-y-2 text-[12px]">
    <div className="font-medium break-words">{label}</div>
    <p className="text-[11px] text-muted-foreground">Each entry below is one team&apos;s own decision. The tile colour combines the latest decision from each team.</p>
    {grouped.length ? <ol reversed className="ml-4 border-l border-border">
      {grouped.map((entry, index) => {
        // a whole-cell grade takes its grade's colour with a dashed ring: it grades the cell, not this target, and sets no colour
        const tone = entry.cellWide ? `border-dashed ${entry.cellWide === "green" ? "border-[var(--team-green-text)] bg-[var(--team-green)] text-[var(--team-green-text)]"
            : entry.cellWide === "yellow" ? "border-[var(--team-yellow-text)] bg-[var(--team-yellow)] text-[var(--team-yellow-text)]"
            : entry.cellWide === "red" ? "border-[var(--team-red-text)] bg-[var(--team-red)] text-[var(--team-red-text)]" : "border-gray-400 bg-gray-100 text-gray-700"}`
          : entry.action.startsWith("accepted") || entry.action.startsWith("decided") ? "border-[var(--team-green-text)] bg-[var(--team-green)] text-[var(--team-green-text)]"
          : entry.action === "flagged" || entry.action === "reported a problem" ? "border-[var(--team-red-text)] bg-[var(--team-red)] text-[var(--team-red-text)]"
          : "border-[var(--team-yellow-text)] bg-[var(--team-yellow)] text-[var(--team-yellow-text)]";
        return <li key={`${entry.id}-${entry.date}-${entry.actor}-${index}`} className="relative pb-3 pl-6 last:pb-0">
          <span aria-hidden="true" className={`absolute -left-[17px] top-0 flex h-8 w-8 items-center justify-center rounded-full border-2 text-[13px] font-bold ${tone}`}>{grouped.length - index}</span>
          <div className="min-w-0 pt-0.5 leading-snug">
            <span className={`inline-block max-w-full rounded-full px-1.5 py-0.5 text-[10px] font-semibold ${tone}`}>{entry.actor} · {entry.action}</span>
            <time dateTime={entry.date} className="mt-1 block text-[11px] font-semibold text-foreground">{dayMonth(entry.date)} {entry.date.slice(0, 4)}</time>
            {entry.cellWide ? null : showCurveId && entry.ids.length > 1 ? <div className="mt-0.5 text-[11px] text-muted-foreground">
              Applies to {curveCount === entry.ids.length ? `all ${entry.ids.length} curves` : `${entry.ids.length} of ${curveCount ?? entry.ids.length} curves`}
              <details className="mt-0.5"><summary className="cursor-pointer text-accent">Show curve IDs</summary><ul className="mt-1 space-y-0.5 break-all text-[10.5px] text-muted-foreground">{entry.ids.map((curveId) => <li key={curveId}>{curveId}</li>)}</ul></details>
            </div> : showCurveId ? <div className="mt-0.5 break-all text-[10.5px] text-muted-foreground">{entry.id}</div> : null}
            {entry.modelPin ? <div className="mt-0.5 break-all text-[10.5px] text-muted-foreground">{entry.modelPin}</div> : null}
            {entry.reviewType ? <div className="mt-0.5 text-[11px] text-muted-foreground">{entry.reviewType}</div> : null}
            {entry.condition ? <p className="mt-1 whitespace-pre-wrap break-words"><span className="font-medium">Condition:</span> {entry.condition}</p> : null}
            {entry.discussion ? <p className="mt-1 whitespace-pre-wrap break-words">{entry.condition ? <span className="font-medium">Why: </span> : null}{withLinks(entry.discussion, repo, commit)}</p> : null}
            {entry.nextAction ? <p className="mt-1 break-words"><span className="font-medium">Next:</span> {entry.nextAction}</p> : null}
            {entry.sourceUrl ? <a href={entry.sourceUrl} target="_blank" rel="noopener noreferrer" className="text-accent underline">Source</a> : null}
          </div>
        </li>;
      })}
    </ol> : <p className="text-muted-foreground">No target-specific Team review has been logged yet.</p>}
    {entries.some((entry) => !entry.discussion) ? <p className="text-[11px] text-muted-foreground">Some earlier decisions have no discussion note.</p> : null}
  </div>;
}
function reviewStatusWord(color: TeamColor, condition: boolean): string {
  return color === "green" && condition ? CONDITION_WORD : TEAM_WORD[color];
}
function ReviewBadge({ color, condition = false, waiting, unallocated = false, label, expanded, onClick, controls }: { color: TeamColor; condition?: boolean; waiting?: string | null; unallocated?: boolean; label: string; expanded: boolean; onClick: (button: HTMLButtonElement) => void; controls: string }) {
  // A yellow target says which side it is waiting on (JL, 1 Dec).
  const word = color === "yellow" && waiting ? waiting : reviewStatusWord(color, condition);
  if (color === "not_counted") return unallocated
    ? <span title="This cost is not allocated to any curve in the cell, so it is in no loss for this hazard; excluded from Team review counts" className="inline-block whitespace-nowrap rounded border border-gray-200 bg-gray-200 px-1.5 py-0.5 text-gray-700">cost unallocated · not counted</span>
    : <span title="Supporting cost follows other modeled damage; excluded from Team review counts" className="inline-block whitespace-nowrap rounded border border-gray-200 bg-gray-200 px-1.5 py-0.5 text-gray-700">{TEAM_WORD[color]}</span>;
  if (color === "white") return <span className={`inline-block whitespace-nowrap rounded border px-1.5 py-0.5 ${TEAM_TILE.white}`}>{TEAM_WORD.white}</span>;
  return <button type="button" onClick={(event) => onClick(event.currentTarget)} aria-haspopup="dialog" aria-expanded={expanded} aria-controls={controls} aria-label={`${word} · show review log for ${label}`}
    className={`whitespace-nowrap rounded border px-1.5 py-0.5 hover:underline focus-visible:outline focus-visible:outline-2 focus-visible:outline-accent ${TEAM_TILE[color]}`}>{color === "green" && condition ? <span aria-hidden="true">{CONDITION_MARK} </span> : null}{word} <span aria-hidden="true">{expanded ? "▴" : "▾"}</span></button>;
}
const BUILDING_WORDS = new Set(["House", "Office", "Warehouse", "Retail"]);
function ExpandTriangle({ open, className = "h-3 w-3" }: { open: boolean; className?: string }) {
  return <svg aria-hidden="true" viewBox="0 0 20 16" className={`${className} shrink-0 fill-current ${open ? "rotate-180" : ""}`}><path d="M1 3h18l-9 11z" /></svg>;
}
function teamCurveStatus(row: TeamRow): string {
  if (row.curves.length && BUILDING_WORDS.has(row.wording) && !row.key.endsWith(":building")) return "Covered by the whole-building curve";
  return CURVE_STATUS[row.damage_call];
}
function teamEvidenceLabel(row: TeamRow): string {
  if (row.short) return row.short;
  if (row.damage_call === "cost_unallocated" && row.wording.startsWith("Replacement fieldwork")) return "Workbook does not allocate fieldwork";
  if (row.wording.startsWith("Earlier r1 workbook")) return "Earlier workbook; current mapping unverified";
  if (row.wording.startsWith("Value crosswalk names grounding")) return "Grounding crosswalk note";
  if (BUILDING_WORDS.has(row.wording)) {
    return row.key.endsWith(":building") ? `${row.wording} whole-building curve` : `${row.wording} curve covers ${row.label.toLowerCase()}`;
  }
  if (row.wording.length <= 55) return row.wording;
  return row.damage_call === "no_direct_damage" ? "Read cell's no-damage rationale" : "Read cell note";
}
const TEAM_TILE: Record<Exclude<TeamColor, "not_counted">, string> = {
  white: "border-[#B8C1BC] bg-card text-foreground",
  yellow: "border-[var(--team-yellow)] bg-[var(--team-yellow)] text-[var(--team-yellow-text)]",
  green: "border-[var(--team-green)] bg-[var(--team-green)] text-[var(--team-green-text)]",
  red: "border-[var(--team-red)] bg-[var(--team-red)] text-[var(--team-red-text)]",
};
function teamPct(value: number, digits = 0): string {
  return `${(value * 100).toFixed(digits).replace(/\.0$/, "")}%`;
}
function teamCounts(team: TeamCell) {
  const counted = team.rows.filter((row) => row.color !== "not_counted");
  return {
    total: counted.length,
    agreed: counted.filter((row) => row.color === "green").length,
    conditional: counted.filter((row) => row.color === "green" && row.condition).length,
    inReview: counted.filter((row) => row.color === "yellow" && !row.decided && !row.to_do).length,
    toDo: counted.filter((row) => row.color === "yellow" && row.to_do).length,
    decided: counted.filter((row) => row.color === "yellow" && row.decided).length,
    notStarted: counted.filter((row) => row.color === "white").length,
    wrong: counted.filter((row) => row.color === "red").length,
    notCounted: team.rows.length - counted.length,
  };
}
type DamageAssessment = NonNullable<NonNullable<TeamCell["cell_review"]>["assessment"]>;
function damageVerdictWord(assessment: DamageAssessment): string {
  if (assessment.grade.startsWith("red")) return /^cannot tell/i.test(assessment.verdict) ? "can’t tell" : "not fine";
  if (assessment.grade.startsWith("amber")) return "conditional use";
  if (/once .*reviewed/i.test(assessment.verdict)) return "screening after review";
  if (assessment.grade.startsWith("green")) return "fine for screening";
  return "no curve";
}
const usd = (v: number) => v >= 1e6 ? `$${(v / 1e6).toFixed(1)}M` : `$${Math.round(v).toLocaleString("en-US")}`;
// What the "Asset value" percentages are shares of, kept to what a reader needs.
function ValueBasis({ basis }: { basis: NonNullable<TeamCell["value_basis"]> }) {
  const physicalShare = basis.installed_usd && basis.total_usd ? Math.round((basis.total_usd / basis.installed_usd) * 100) : null;
  const plant = (basis.label ?? "").split(" (")[0].split(" · ")[0];
  return <div className="basis-full space-y-1 rounded border border-border bg-card px-2.5 py-2 text-[12px] leading-snug">
    {physicalShare && basis.installed_usd ? <p>The percentages are shares of the <strong>physical plant</strong>, {usd(basis.total_usd ?? 0)} ({plant}).
      That is <strong>{physicalShare}% of the installed cost</strong> ({usd(basis.installed_usd)}); the other {100 - physicalShare}% (design, fees, grid upgrade)
      is never lost.</p>
      : <p>The percentages are shares of {basis.label}.</p>}
    {basis.cell_lines.length ? <p>The cell itself uses different value shares:{" "}
      {basis.cell_lines.map((l) => `${l.lines.replace(/ — listed as the cell gives them, not added up/, "").replace(/ %/g, "%")} (here ${Math.round(l.share * 1000) / 10}%)`).join("; ")}.</p> : null}
  </div>;
}
// How many of the asset's parts this hazard can damage, and how many of those have a curve (and one Hazard uses).
// A part's latest Damage decision wins over the cell's own call: a decided "no direct damage" is not damageable, a
// withheld or to-do part is. Cost-only rows (fieldwork, unallocated cost) are not parts.
function partsSummary(team: TeamCell): string {
  const parts = team.rows.filter((row) => !["cost_unallocated", "cost_follows", "not_damage_unit"].includes(row.damage_call ?? ""));
  const call = (row: TeamCell["rows"][number]) => {
    const w = row.waiting ?? "";
    if (/no direct damage/.test(w) || row.damage_call === "no_direct_damage") return "none";
    if (row.curves.length || /withheld|to do/.test(w) || ["possible_no_curve", "partly_covered", "has_curve"].includes(row.damage_call ?? "")) return "damage";
    return "unknown";
  };
  const damaged = parts.filter((row) => call(row) === "damage");
  const withCurve = damaged.filter((row) => row.curves.length);
  const used = withCurve.filter((row) => row.curves.some((curve) => !curve.not_run));
  const unknown = parts.filter((row) => call(row) === "unknown").length;
  return `${damaged.length} of ${parts.length} can be damaged · ${withCurve.length} of those ${damaged.length} have a curve`
    + (used.length !== withCurve.length ? ` (${used.length} used by Hazard)` : "") + (unknown ? ` · ${unknown} not decided` : "");
}
// The cell's whole-cell Damage grades (19 Nov, 30 Nov) as entries of a target's own timeline, greyed and labelled:
// they grade the cell's curves together, not this target, and never set its colour. A grade the target already has
// its own entry for (same date and source) is not repeated.
function cellWideEntries(assessment: DamageAssessment, entries: LogEntry[], scopeLabel: string, target: string, currentPin?: string | null): LogEntry[] {
  const previous = assessment.previous as DamageAssessment | undefined;
  return [assessment, ...(previous ? [previous] : [])]
    .filter((record) => !entries.some((entry) => entry.date === record.date && entry.source === record.source))
    .map((record) => ({
      id: `cell:${record.date}`, date: record.date, actor: "Damage", cellWide: cellWideTone(record),
      action: `cell-wide grade: ${damageVerdictWord(record)}`,
      reviewType: `Cell view (${scopeLabel}): a grade for the cell's curves together, not this ${target} alone; it does not set this colour`,
      // the verdict's note on the old review page's state is about the page, not the curves
      discussion: `Verdict: ${record.verdict.replace(/\s*\(page frozen[^)]*\)/, "")}${record.finding ? `\n${record.finding}` : ""}`,
      modelPin: record.model_pin ? `${record.model_pin}${currentPin && record.model_pin !== currentPin ? " · earlier model" : ""}` : undefined,
      source: record.source,
    }));
}
function cellWideTone(record: DamageAssessment): "green" | "yellow" | "red" | "grey" {
  if (record.grade.startsWith("red")) return "red";
  if (record.grade.startsWith("amber") || /once .*reviewed/i.test(record.verdict)) return "yellow";
  return record.grade.startsWith("green") ? "green" : "grey";
}
// newest first; on the same day a target's own entries come before the whole-cell grade
function withCellWide(entries: LogEntry[], extra: LogEntry[]): LogEntry[] {
  return [...entries, ...extra].map((entry, order) => ({ entry, order }))
    .sort((a, b) => b.entry.date.localeCompare(a.entry.date) || Number(!!a.entry.cellWide) - Number(!!b.entry.cellWide) || a.order - b.order)
    .map(({ entry }) => entry);
}
function teamTileDetail(team: TeamCell, currentPin?: string | null): string {
  const counts = teamCounts(team);
  const open = counts.total - counts.agreed;
  if (!counts.total) return "No counted subsystems";
  if (team.cell_review?.assessment) {
    const assessment = team.cell_review.assessment;
    if (assessment.model_pin && currentPin && assessment.model_pin !== currentPin) return `${counts.inReview} in review · earlier Damage assessment`;
    return `Damage: ${damageVerdictWord(assessment)}`;
  }
  if (team.color === "green") return `${counts.agreed}/${counts.total} agreed${counts.conditional ? ` · ${counts.conditional} with condition` : ""}`;
  if (team.color === "red") return `${open} open · ${counts.wrong} flagged`;
  if (team.cell_review && !counts.inReview) return "Damage review recorded · targets not in review";
  if (team.color === "yellow") return `${open} open · ${counts.inReview} in review`;
  return `${counts.notStarted} not started`;
}
// what was done about a curve for a part that has none (hand-written notes, team_review.json no_curve_notes)
const DONE_STATUS: Record<NoCurveNoteData["status"], string> = {
  not_looked: "Not looked into", named: "Named, not researched", searched: "Searched, nothing usable",
  found: "Evidence found, no curve built", deferred: "Deferred by a written decision", no_damage: "Decided: no direct damage", elsewhere: "Priced inside another curve",
};
function NoCurveNote({ done, label, repo, commit }: { done: NoCurveNoteData; label: string; repo: string; commit: string }) {
  const url = teamSourceUrl(repo, commit, done.source ?? null);
  return <div className="min-w-[1000px] border-b border-border/40 bg-muted/30 px-3 py-2 text-[12px] leading-snug" role="note" aria-label={`What was done about a curve for ${label}`}>
    <p><span className="font-semibold">What was done: {DONE_STATUS[done.status]}.</span> {withLinks(done.cell_says, repo, commit)}
      {url ? <> <a href={url} target="_blank" rel="noopener noreferrer" className="text-accent underline hover:text-accent/80">Where the cell says this ↗</a></> : null}</p>
    {done.review ? <p className="mt-1"><span className="font-medium">{done.review_source ?? "30 Nov curve review"}:</span> {withLinks(done.review, repo, commit)}</p> : null}
    {done.checked ? <p className="mt-1 text-[10.5px] text-muted-foreground">Read from the cell&apos;s files on {done.checked}.</p> : null}
  </div>;
}
// "[words](docs/path)" in a hand-written note or entry becomes a link to that file at the page's commit
function withLinks(text: string, repo?: string, commit?: string): React.ReactNode[] {
  const parts: React.ReactNode[] = [];
  const pattern = /\[([^\]]+)\]\((docs\/[^)\s]+)\)/g;
  let last = 0;
  for (const match of text.matchAll(pattern)) {
    parts.push(text.slice(last, match.index));
    // a folder (no file extension) opens as a GitHub folder view
    const isFolder = !/\.[A-Za-z0-9]+(#.*)?$/.test(match[2].split("/").pop() ?? "");
    const url = repo && commit ? (isFolder ? `${repo}/tree/${commit}/${match[2]}` : teamSourceUrl(repo, commit, match[2])) : null;
    parts.push(url ? <a key={match.index} href={url} target="_blank" rel="noopener noreferrer" className="text-accent underline hover:text-accent/80">{match[1]}</a> : match[1]);
    last = (match.index ?? 0) + match[0].length;
  }
  parts.push(text.slice(last));
  return parts;
}
function teamSourceUrl(repo: string, commit: string, source: string | null): string | null {
  if (!source) return null;
  const path = source.split(" · ")[0].split(" §")[0];
  return path.startsWith("docs/") && !path.includes("..") ? `${repo}/blob/${commit}/${path}` : null;
}
const STATUS_WORD: Record<string, string> = { live: "live", proposal: "proposal", reused: "reused", gap: "no curve yet" };
// a tile's status is its shade, in every view: live white, proposal grey, reused dashed, no curve yet dark grey
const STATUS_TILE: Record<string, string> = {
  live: "border-border bg-[var(--tile-live)]",
  proposal: "border-border bg-[var(--tile-proposal)]",
  reused: "border-dashed border-[var(--tile-reused-border)] bg-[var(--tile-live)]",
  gap: "border-border bg-[var(--tile-gap)]",
};
// A curve Hazard does not use, said in the Curve O/X cell rather than an extra column; hovering says why.
// "not used by Hazard" when no curve of the row is used, "n of m not used by Hazard" when only some are.
function NotRunTag({ curves }: { curves: { id: string; not_run?: string | null }[] }) {
  const off = curves.filter((c) => c.not_run);
  if (!off.length) return null;
  const words = off.length === curves.length ? "not used by Hazard" : `${off.length} of ${curves.length} not used by Hazard`;
  const why = off.map((c) => (curves.length > 1 ? `• ${c.id}: ` : "") + c.not_run).join("\n");
  return <span title={`Why Hazard does not use ${off.length === 1 ? "this curve" : "these curves"}:\n${why}`}
    className="cursor-help whitespace-nowrap rounded border border-gray-200 bg-gray-100 px-1 text-[10.5px] leading-[16px] text-gray-600">{words}</span>;
}
const TEAM_PANEL_COLUMNS = "minmax(170px,1.1fr) 64px minmax(130px,.55fr) minmax(170px,.5fr) minmax(190px,1.1fr) minmax(290px,1.2fr)";

// "2026-10-19" → "19 Oct"
function dayMonth(iso: string): string {
  const d = /^(\d{4})-(\d{2})-(\d{2})/.exec(iso);
  return d ? `${Number(d[3])} ${["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][Number(d[2]) - 1]}` : iso;
}

// the profile's value, in up to five parts that add up to all of it; a part under half a percent is left out
export function valueWords(v: ValueSplit | null | undefined, long = false): string {
  if (!v) return "no value budget for this asset";
  if (v.reason !== undefined) return v.reason;
  const parts: [number, string][] = [[v.priced, "priced"], [v.partly, "partly priced"], [v.no_damage, "no direct damage"], [v.not_run ?? 0, "curve not used by Hazard"], [v.not_priced, "not priced"]];
  const shown = parts.filter(([n]) => n >= 0.005).map(([n, w]) => `${fmtPct(n)} ${w}`).join(" · ");
  return long ? `${shown} (${v.basis})` : shown;
}

function second(t: LibraryTile, lens: string): string {
  if (t.status === "gap") return "see why";
  if (lens === "occurrence") return t.occurrence.label === "not searched" || t.occurrence.label === "no register" ? "field reports: not searched" : `field reports: ${t.occurrence.label}`;
  if (lens === "value") return valueWords(t.value_split);
  if (lens === "review") return t.review.review ? `reviewed by ${t.review.review.by}` : t.review.entry_read_on ? `read by an agent on ${dayMonth(t.review.entry_read_on)}` : "read by an agent";
  return t.word ?? "no tier stated";
}

function TileBox({ t, lens, tabIndex, onKey, rc }: { t: LibraryTile; lens: string; tabIndex?: number; onKey?: (e: React.KeyboardEvent<HTMLElement>) => void; rc?: string }) {
  const gap = t.status === "gap";
  const title = [t.summary, t.halves, lens === "value" && t.value_split ? valueWords(t.value_split, true) : null, t.building_parts?.length ? `${t.building} rows: ${t.building_parts.join(", ")}` : null].filter(Boolean).join("\n");
  return (
    <Link
      href={t.href}
      data-rc={rc}
      tabIndex={tabIndex}
      onKeyDown={onKey}
      aria-label={lens === "evidence" ? t.aria_label : `${t.aria_label}; ${second(t, lens)}`}
      title={title}
      className={`flex h-[52px] w-full flex-col justify-center rounded-md border px-2 hover:border-accent/60 ${STATUS_TILE[t.status]}`}
    >
      <span className="flex items-baseline gap-1.5 text-[12px] font-medium">
        <span className="text-foreground">{STATUS_WORD[t.status]}</span>
        {t.partial && !gap ? <span className="text-[11px] font-normal text-muted-foreground">· partial</span> : null}
        {t.no_evaluator ? <span className="ml-auto whitespace-nowrap text-[11px] font-normal text-muted-foreground">not drawn</span> : null}
      </span>
      <span className="truncate text-[12px] text-[var(--tile-muted)]">{second(t, lens)}</span>
    </Link>
  );
}

function TeamTile({ t, team, open, onClick, rc, tabIndex, onKey }: { t: LibraryTile; team: TeamCell; open: boolean; onClick: () => void; rc: string; tabIndex: number; onKey: (e: React.KeyboardEvent<HTMLElement>) => void }) {
  const counts = teamCounts(team);
  const detail = teamTileDetail(team, t.identity.consumer_pin);
  return <div className={`flex h-[52px] w-full items-stretch overflow-hidden rounded-md border ${TEAM_TILE[team.color]}`}>
    <Link href={t.href} data-rc={rc} tabIndex={tabIndex} onKeyDown={onKey}
      aria-label={`Open ${t.title} cell page; ${team.color === "green" && counts.conditional ? CONDITION_WORD : TEAM_WORD[team.color]}; ${detail}`}
      title={`${team.cell_review?.assessment ? `Damage assessment of the whole ${team.cell_review.assessment.scope ? "building type" : "cell"}${team.cell_review.assessment.model_pin ? ` on ${team.cell_review.assessment.model_pin}` : ""}: ${team.cell_review.assessment.verdict} ${team.cell_review.assessment.finding} This is separate from Team agreement. ` : ""}${counts.agreed} agreed${counts.conditional ? ` (${counts.conditional} with condition)` : ""} · ${counts.inReview} in review · ${counts.notStarted} not in review · ${counts.wrong} flagged, of ${counts.total} counted subsystems. Model coverage is separate from Team review.`}
      className="flex min-w-0 flex-1 flex-col justify-center px-1.5 text-left hover:brightness-95 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-[-2px]">
      <span className="truncate text-[12px] font-semibold">{team.color === "green" && counts.conditional ? `${CONDITION_MARK} ${CONDITION_WORD}` : TEAM_WORD[team.color]}</span>
      {detail ? <span className="truncate text-[10.5px]">{detail}</span> : null}
    </Link>
    <button type="button" onClick={onClick} aria-expanded={open} aria-label={`${open ? "Close" : "Open"} ${t.title} subsystem review`}
      className="flex w-7 shrink-0 items-center justify-center border-l border-current/20 hover:bg-black/10 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-[-2px]">
      <ExpandTriangle open={open} />
    </button>
  </div>;
}

function TeamPanel({ team, title, scopeLabel, href, repo, commit, valueSplit, entryId, currentPin }: { team: TeamCell; title: string; scopeLabel: string; href: string; repo: string; commit: string; valueSplit: ValueSplit | null | undefined; entryId: string; currentPin?: string | null }) {
  const [open, setOpen] = useState<string | null>(null);
  const [doneOpen, setDoneOpen] = useState<string | null>(null);
  const [basisOpen, setBasisOpen] = useState(false);
  const [openLog, setOpenLog] = useState<ReviewSelection | null>(null);
  const logTrigger = useRef<HTMLButtonElement | null>(null);
  const showLog = (button: HTMLButtonElement, selection: ReviewSelection) => {
    logTrigger.current = button;
    setOpenLog(selection);
  };
  const closeLog = () => {
    setOpenLog(null);
    requestAnimationFrame(() => logTrigger.current?.focus());
  };
  const counts = teamCounts(team);
  const assessment = team.cell_review?.assessment;
  const reviewSummary = [
    [counts.agreed, counts.conditional ? `agreed (${counts.conditional} with condition)` : "agreed"], [counts.inReview, "in review"], [counts.decided, "Damage decided"], [counts.toDo, "Damage to do"],
    [counts.notStarted, "not in review"], [counts.wrong, "flagged"], [counts.notCounted, "not counted"],
  ].filter(([count]) => Number(count) > 0).map(([count, label]) => `${count} ${label}`).join(" · ");
  const valueSummary = valueSplit && "priced" in valueSplit
    ? ([
        [valueSplit.priced, "priced"], [valueSplit.partly, "partly priced"],
        [valueSplit.no_damage, "assumed no direct damage"], [valueSplit.not_run ?? 0, "curve not used by Hazard"], [valueSplit.not_priced, "not priced"],
      ] as [number, string][]).filter(([share]) => share >= 0.005).map(([share, label]) => `${teamPct(share)} ${label}`).join(" · ")
    : valueSplit?.reason ?? "No value budget";
  return <div className="rounded-md border border-border bg-card p-3 text-[12px]">
    <Drawer open={openLog !== null} title="Review record" onClose={closeLog} width={560}>
      {openLog ? <div className="space-y-3">
        <div className="flex flex-wrap gap-x-5 gap-y-2">
          <div><span className="text-[11px] text-muted-foreground">Team decision for this {openLog.key.startsWith("curve:") ? "curve" : openLog.key.startsWith("row:") ? "subsystem" : "cell"}</span><div className="mt-1"><span className={`inline-block rounded border px-1.5 py-0.5 text-[12px] ${openLog.color === "not_counted" ? "bg-muted" : TEAM_TILE[openLog.color]}`}>{openLog.color === "green" && openLog.condition ? `${CONDITION_MARK} ` : ""}{openLog.color === "yellow" && openLog.waiting ? openLog.waiting : reviewStatusWord(openLog.color, !!openLog.condition)}</span></div></div>
        </div>
        {(() => {
          // a part with no curve was not graded by the cell's reviews, so its timeline carries no whole-cell grade
          const noCurvePart = openLog.key.startsWith("row:") && !openLog.curveCount;
          const target = openLog.key.startsWith("curve:") ? "curve" : openLog.key.startsWith("row:") ? "subsystem" : "target";
          const extra = assessment && !noCurvePart ? cellWideEntries(assessment, openLog.entries, scopeLabel, target, currentPin) : [];
          return <>
            <ReviewLog id={`review-log-${entryId}`} label={openLog.label} entries={withCellWide(openLog.entries, extra)} showCurveId={openLog.showCurveId} curveCount={openLog.curveCount} repo={repo} commit={commit} />
            {assessment && noCurvePart && !openLog.entries.length
              ? <p className="border-t border-border pt-2 text-[12px] text-muted-foreground">This part has no curve; the cell&apos;s Damage reviews did not grade it.</p> : null}
          </>;
        })()}
      </div> : null}
    </Drawer>
    <div className="mb-2 flex items-center justify-between"><strong>{title}</strong><Link href={href} className="text-accent underline">Open Damage cell</Link></div>
    <div className="mb-2 flex flex-wrap gap-x-6 gap-y-1 rounded-md border border-border bg-muted/30 px-2 py-1.5">
      <p><strong>Review:</strong> {reviewSummary || "No counted subsystems"}</p>
      <p className="flex items-center gap-1.5"><strong>Asset value:</strong> {valueSummary}
        {team.value_basis ? <button type="button" onClick={() => setBasisOpen((v) => !v)} aria-expanded={basisOpen}
          title="What these percentages are shares of" className={`flex h-5 w-5 items-center justify-center rounded-full border text-[11px] ${basisOpen ? "border-accent bg-accent text-white" : "border-border text-muted-foreground"}`}>?</button> : null}</p>
      <p><strong>Parts:</strong> {partsSummary(team)}</p>
      {basisOpen && team.value_basis ? <ValueBasis basis={team.value_basis} /> : null}
    </div>
    <div className="overflow-x-auto">
    <div className="grid min-w-[1000px] gap-x-3 border-b border-border pb-1 font-semibold" style={{ gridTemplateColumns: TEAM_PANEL_COLUMNS }}>
      <span>Subsystem</span><span>Share</span>
      <span className="whitespace-nowrap">Damage possible? <InfoHint label="Definitions for damage and cost labels"><div className="space-y-1.5"><p><strong>O (letter O):</strong> The cell treats physical damage as possible under this hazard. The Curve column shows whether it models that damage.</p><p><strong>X:</strong> The cell assumes no direct damage. This is an assumption, not proof of immunity.</p><p><strong>Unknown:</strong> The cell&apos;s treatment has not been established here.</p><p><strong>N/A:</strong> This row is not a physical damage unit.</p><p><strong>Cost included:</strong> The model adds this support cost once with damage to other parts.</p><p><strong>Cost unallocated:</strong> The cell identifies the support cost, but the model does not yet include it in priced loss.</p></div></InfoHint></span>
      <span className="whitespace-nowrap">Curve O/X <InfoHint label="What curve O and X mean"><strong>O (letter O)</strong> means a curve covers this row, including a whole-building curve. <strong>X</strong> means this row has no curve of its own. A cost row can have X and still be included with damage modeled for other parts. These symbols describe the model, not whether damage has occurred.</InfoHint></span>
      <span className="whitespace-nowrap">Cell explanation <InfoHint align="right" label="What cell explanation includes">This column summarizes what the damage cell&apos;s dossier, workbook, or curve record says about this row. It may explain why the row has a curve, has no curve, or is treated as a support cost. Click linked text to read the underlying file. This is the cell&apos;s modeling basis, not the Team&apos;s review decision. The <strong>?</strong> beside a part with no curve opens a note on what was done: not looked into, named but not researched, searched with nothing usable, evidence found but no curve built, deferred by a written decision, or decided it takes no direct damage. “No row-specific treatment in dashboard catalogue” means the current catalogue has no explicit match; it does not prove the workbook is silent. An older workbook note is marked when its mapping to the displayed artifact has not been verified.</InfoHint></span><span>Color</span>
    </div>
    {team.rows.map((row) => <Fragment key={row.key}>
      <div className="grid min-w-[1000px] items-center gap-x-3 border-b border-border/60 py-1.5" style={{ gridTemplateColumns: TEAM_PANEL_COLUMNS }}>
        <span className="min-w-0 truncate" title={row.label}>{row.curves.length ? <button type="button" onClick={() => setOpen(open === row.key ? null : row.key)} aria-expanded={open === row.key} aria-label={`${open === row.key ? "Collapse" : "Expand"} ${row.label} curves`} className="inline-flex max-w-full items-center gap-1 text-left hover:underline"><span className="truncate">{row.label}</span><ExpandTriangle open={open === row.key} /></button> : row.label}</span>
        <span className="whitespace-nowrap">{row.share == null ? "unknown" : teamPct(row.share, 1)}</span>
        <span className="truncate font-medium" title={DAMAGE_EXPLANATION[row.damage_call]} aria-label={`${DAMAGE_STATUS[row.damage_call]}: ${DAMAGE_EXPLANATION[row.damage_call]}`}>{DAMAGE_STATUS[row.damage_call]}</span>
        <span className="flex items-center gap-1.5"><span className="font-sans font-bold" title={teamCurveStatus(row)} aria-label={`${row.curves.length ? "Letter O" : "X"}: ${teamCurveStatus(row)}`}>{row.curves.length ? "O" : "X"}</span>
          <NotRunTag curves={row.curves} /></span>
        <span className="flex min-w-0 items-start gap-1">
        <span className={row.reason_codes?.length ? "min-w-0 whitespace-normal text-[12px] leading-snug" : "min-w-0 truncate"}
          title={row.reason_codes?.length ? `${row.wording}\nThe cell's own codes: ${row.reason_codes.join(", ")}` : row.wording}>
          {row.reason_codes?.length
            ? (teamSourceUrl(repo, commit, row.source)
              ? <a href={teamSourceUrl(repo, commit, row.source)!} target="_blank" rel="noopener noreferrer" className="text-accent underline hover:text-accent/80">{row.wording}</a>
              : <span className="text-muted-foreground">{row.wording}</span>)
            : teamSourceUrl(repo, commit, row.source)
            ? <a href={teamSourceUrl(repo, commit, row.source)!} target="_blank" rel="noopener noreferrer" aria-label={row.wording} className="text-accent underline hover:text-accent/80">{teamEvidenceLabel(row)}</a>
            : <span className="text-muted-foreground">{teamEvidenceLabel(row)}</span>}
        </span>
        {row.done ? <button type="button" onClick={() => setDoneOpen(doneOpen === row.key ? null : row.key)} aria-expanded={doneOpen === row.key}
          aria-label={`What was done about a curve for ${row.label}`} title="What was done about a curve for this part"
          className={`mt-px shrink-0 rounded-full border px-1.5 text-[10.5px] leading-[16px] ${doneOpen === row.key ? "border-accent bg-accent text-white" : "border-border text-muted-foreground hover:border-accent hover:text-accent"}`}>?</button> : null}
        </span>
        <span className="whitespace-nowrap"><ReviewBadge color={row.color} condition={row.condition} waiting={row.waiting} unallocated={row.damage_call === "cost_unallocated"} label={row.label} expanded={openLog?.key === `row:${row.key}`} onClick={(button) => showLog(button, { key: `row:${row.key}`, label: row.label, color: row.color, condition: row.condition, waiting: row.waiting, entries: reviewEntries(entryId, row), showCurveId: row.curves.length > 1, curveCount: row.curves.length })} controls={`review-log-${entryId}`} /></span>
      </div>
      {doneOpen === row.key && row.done ? <NoCurveNote done={row.done} label={row.label} repo={repo} commit={commit} /> : null}
      {open === row.key && row.curves.map((curve) => <Fragment key={curve.id}><div className="grid min-w-[1000px] items-center gap-x-3 border-b border-border/40 bg-muted/30 py-1" style={{ gridTemplateColumns: TEAM_PANEL_COLUMNS }}>
        <Link href={`${href}/curves/${curve.id}`} title={curve.id} className="min-w-0 truncate pl-4 text-accent hover:underline">{curve.id}</Link>
        <span>{row.curves.length > 1 ? "alternative" : row.share == null ? "unknown" : teamPct(row.share, 1)}</span>
        <span className="font-medium" title={DAMAGE_EXPLANATION.has_curve} aria-label={`O: ${DAMAGE_EXPLANATION.has_curve}`}>O</span>
        <span className="flex items-center gap-1.5"><span className="font-sans font-bold" title="A curve models possible damage" aria-label="Letter O: A curve models possible damage">O</span>
          <NotRunTag curves={[curve]} /></span>
        <span className="min-w-0 truncate">{teamSourceUrl(repo, commit, curve.source)
          ? <a href={teamSourceUrl(repo, commit, curve.source)!} target="_blank" rel="noopener noreferrer" title={curve.source ?? undefined} className="text-accent underline hover:text-accent/80">Curve record</a>
          : "Curve record"}</span>
        <span className="whitespace-nowrap"><ReviewBadge color={curve.color} condition={curve.condition} waiting={curve.waiting} label={curve.id} expanded={openLog?.key === `curve:${curve.id}`} onClick={(button) => showLog(button, { key: `curve:${curve.id}`, label: curve.id, color: curve.color, condition: curve.condition, waiting: curve.waiting, entries: reviewEntries(entryId, row, curve.id), showCurveId: false })} controls={`review-log-${entryId}`} /></span>
      </div></Fragment>)}
    </Fragment>)}
    </div>
  </div>;
}

// An asset page's curves: one tile per hazard, the library's own tile (Status / Evidence view) under the hazard's name.
export function CurveTiles({ tiles, hazards }: { tiles: Record<string, LibraryTile>; hazards: { slug: string; label: string }[] }) {
  const shown = hazards.filter((h) => tiles[h.slug]);
  return (
    <ul className="grid gap-1.5 px-3 pb-3 sm:grid-cols-3 xl:grid-cols-6">
      {shown.map((h) => (
        <li key={h.slug}>
          <div className="px-0.5 pb-0.5 text-[11px] font-semibold uppercase tracking-wide text-muted-foreground">{h.label}</div>
          <TileBox t={tiles[h.slug]} lens="evidence" />
        </li>
      ))}
    </ul>
  );
}

export function Library({ m }: { m: ManifestV3 }) {
  const [lensParam, setLensParam] = useUrlParam("lens");
  const [openTeam, setOpenTeam] = useState<string | null>(null);
  // the status is the tile's first line and shade in every view, so the views are only for the second line
  const lenses = ["team", ...m.lenses.filter((l) => l !== "status" && l !== "team" && (SHOW_FIELD_REPORTS || l !== "occurrence"))];
  const lens = lenses.includes(lensParam ?? "") ? (lensParam as string) : "team";
  const setLens = (l: string) => setLensParam(l === "team" ? null : l);
  // the five catalogue hazards, then heat: no cell, but its research so far is linked from the tile
  const hazards = m.hazards.filter((h) => !h.outside_the_five || h.slug === "heat");
  const grid = useRef<HTMLDivElement>(null);
  const cats = m.library.filter((c) => c.types.length);
  const rowsFlat = cats.flatMap((c) => c.types);
  const onKey = (r: number, c: number) => (e: React.KeyboardEvent<HTMLElement>) => {
    const d: Record<string, [number, number]> = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] };
    const mv = d[e.key];
    if (!mv) return;
    e.preventDefault();
    const target = grid.current?.querySelector<HTMLElement>(`[data-rc="${r + mv[0]}-${c + mv[1]}"]`);
    if (target) {
      grid.current?.querySelectorAll<HTMLElement>("[data-rc]").forEach((el) => (el.tabIndex = -1));
      target.tabIndex = 0;
      target.focus();
    }
  };
  const planned = m.library.filter((c) => c.planned && !c.types.length).map((c) => c.label);
  return (
    <div>
      <div className="flex flex-wrap items-center gap-2 text-[12px]">
        <span className="text-muted-foreground">Show</span>
        <div role="radiogroup" aria-label="Library lens" className="inline-flex rounded-md border border-border bg-card p-0.5">
          {lenses.map((l) => (
            <button key={l} type="button" role="radio" aria-checked={lens === l} onClick={() => setLens(l)} className={`rounded px-2 py-0.5 ${lens === l ? "bg-accent/10 text-accent" : "text-muted-foreground hover:text-foreground"}`}>
              {LENS_LABEL[l] ?? l}
            </button>
          ))}
        </div>
        <InfoHint label="How to read a tile">
          {/* the words themselves are in "What the words mean" above; this says only how to use the grid */}
          {lens === "team" ? <div>Click a tile to open its cell page. Click its triangle to see subsystems, then click a subsystem to see its curves. Click a colored status badge to read its review log. Included support costs are excluded from review counts; unallocated support costs remain in review.</div> : <div className="space-y-1">
            <div>A tile&apos;s first line and shade say what exists; the second line is the view chosen here.</div>
            <div>Hover a tile for both halves of its evidence: <span className="italic">damage at each hazard level</span> and <span className="italic">the dollar value it is applied to</span>.</div>
          </div>}
        </InfoHint>
        <span className="ml-auto text-muted-foreground">{lens === "team" ? "a tile opens the cell page · its triangle opens the team review" : "a type's name opens what its curves cover · a tile opens the curve"}</span>
      </div>
      <div ref={grid} role="grid" aria-label="Damage-curve library: asset types by hazard" className="mt-2 overflow-x-auto">
        <div className="grid min-w-[860px] gap-1" style={{ gridTemplateColumns: `200px repeat(${hazards.length}, minmax(128px, 1fr))` }}>
          <div role="columnheader" className="px-2 py-1 text-[11px] font-semibold uppercase tracking-wide text-muted-foreground">Asset type</div>
          {hazards.map((h) => (
            <div key={h.slug} role="columnheader" className="px-2 py-1 text-[11px] font-semibold uppercase tracking-wide text-muted-foreground">{h.label}</div>
          ))}
          {cats.map((c) => (
            <div key={c.slug} role="rowgroup" className="contents">
              <div role="row" className="contents">
                <div role="rowheader" className="col-span-full mt-2 flex items-baseline gap-2 border-b border-border px-2 pb-1 text-[12px] font-semibold uppercase tracking-wide">
                  {c.label}
                  {c.planned_types.length ? <span className="font-normal normal-case tracking-normal text-muted-foreground">planned: {c.planned_types.join(", ").toLowerCase()}</span> : null}
                </div>
              </div>
              {c.types.map((t) => {
                const r = rowsFlat.indexOf(t);
                return (
                  <Fragment key={t.slug}>
                  <div role="row" className="contents">
                    <div role="rowheader" className="flex flex-col justify-center px-2 leading-tight">
                      <Link href={t.href} className="text-[13px] font-medium hover:text-accent hover:underline" title={t.profile ?? `Open ${t.label}`}>{t.label}</Link>
                      {t.building ? <span className="text-[11.5px] text-muted-foreground">{t.building.toLowerCase()}</span> : null}
                    </div>
                    {hazards.map((h, ci) => {
                      const tile = t.tiles[h.slug];
                      return (
                        <div key={h.slug} role="gridcell" className="contents">
                          {tile ? (
                            lens === "team" && tile.team ? <TeamTile t={tile} team={tile.team} open={openTeam === `${r}-${ci}`} onClick={() => setOpenTeam(openTeam === `${r}-${ci}` ? null : `${r}-${ci}`)} rc={`${r}-${ci}`} tabIndex={r === 0 && ci === 0 ? 0 : -1} onKey={onKey(r, ci)} />
                            : <TileBox t={tile} lens={lens} rc={`${r}-${ci}`} tabIndex={r === 0 && ci === 0 ? 0 : -1} onKey={onKey(r, ci)} />
                          ) : (
                            <span className="flex h-[52px] items-center justify-center rounded-md border border-dashed border-border/60 text-[11.5px] text-muted-foreground">no entry</span>
                          )}
                        </div>
                      );
                    })}
                  </div>
                  {lens === "team" && openTeam?.startsWith(`${r}-`) ? (() => {
                    const h = hazards[Number(openTeam.split("-")[1])];
                    const tile = t.tiles[h?.slug];
                    return tile?.team ? <div role="row" className="col-span-full"><TeamPanel team={tile.team} title={tile.title} scopeLabel={t.building ? `${tile.title.split(" × ")[0]} × ${t.label}` : tile.title} href={tile.href} repo={m.repo.url} commit={m.link_commit} valueSplit={tile.value_split} entryId={tile.entry_id} currentPin={tile.identity.consumer_pin} /></div> : null;
                  })() : null}
                  </Fragment>
                );
              })}
            </div>
          ))}
        </div>
      </div>
      <p className="mt-2 px-1 text-[12px] text-muted-foreground">
        {SHOW_FIELD_REPORTS ? "Heat, icing and lightning have no damage curve yet; battery storage keeps field-report registers for them." : "Icing and lightning are not shown: no curve and no research yet."}
        {planned.length ? ` Planned categories: ${planned.join(", ").toLowerCase()}.` : ""}
      </p>
    </div>
  );
}
