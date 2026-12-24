import type { Named, SyntheticProvenance } from "../read/contract.ts";

export type Absent = { readonly state: "unknown" } | { readonly state: "unavailable" };
export type Scalar<T> = { readonly state: "usable"; readonly value: T } | Absent;
/** Note numbers. A reported list is `incomplete` by contract, even when it is empty. */
export type NoteList = { readonly state: "incomplete"; readonly value: readonly number[] } | Absent;

type Marked = { readonly synthetic: true; readonly rights: "project_owned_synthetic"; readonly provenance: SyntheticProvenance };

export type MockRecord = Marked & {
  readonly profile_id: string;
  readonly name: Scalar<string>;
  readonly brand: Scalar<string>;
  readonly concentration: Scalar<string>;
  readonly release_year: Scalar<number>;
  readonly top: NoteList;
  readonly heart: NoteList;
  readonly base: NoteList;
  readonly general: NoteList;
};

export type ExtraField<T> = { readonly state: "known"; readonly value: T } | { readonly state: "unknown" };
/** Mock-only editorial additions, kept apart from the record (DPT-PLAN-014 D-V12-4). */
export type MockExtras = {
  readonly profile_id: string;
  readonly family: ExtraField<string>;
  readonly accords: ExtraField<readonly string[]>;
};

export type MockDataset = {
  readonly brands: readonly Named[];
  readonly notes: readonly Named[];
  readonly families: readonly { readonly id: string; readonly label: string }[];
  readonly records: readonly MockRecord[];
  readonly extras: readonly MockExtras[];
};
