import { describe, expect, it } from "vitest";
import { cn } from "./utils";

describe("class merging", () => {
  it("resolves conflicting Tailwind utilities", () => {
    expect(cn("px-2", false, "px-4")).toBe("px-4");
  });
});
