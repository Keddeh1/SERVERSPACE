import { readFileSync } from "node:fs";

export function readExecutionProfile() {
  const explicit = process.env.KEDDEH_EXECUTION_PROFILE;
  if (explicit !== undefined) {
    if (!["managed-linux", "portable"].includes(explicit)) throw new Error("Invalid KEDDEH_EXECUTION_PROFILE");
    return explicit;
  }
  let settings;
  try {
    settings = JSON.parse(readFileSync(new URL("../.sites-runtime/execution-profile.json", import.meta.url), "utf8"));
  } catch (error) {
    // Clean clones and remote builds have no checkout-local selection.
    if (error.code === "ENOENT") return "portable";
    throw error;
  }
  if (!["managed-linux", "portable"].includes(settings?.executionProfile)) {
    throw new Error("Invalid local execution profile; set KEDDEH_EXECUTION_PROFILE or correct the local configuration.");
  }
  return settings.executionProfile;
}
