export interface ModuleBoundaryRule {
  sourceTag: string;
  onlyDependOnLibsWithTags: string[];
}

export const WORKSPACE_BOUNDARY_RULES: ModuleBoundaryRule[] = [
  { sourceTag: "type:app", onlyDependOnLibsWithTags: ["type:feature", "type:ui", "type:domain"] },
  { sourceTag: "type:feature", onlyDependOnLibsWithTags: ["type:ui", "type:domain", "type:util"] },
  { sourceTag: "type:domain", onlyDependOnLibsWithTags: ["type:util"] },
  { sourceTag: "type:util", onlyDependOnLibsWithTags: [] }
];
