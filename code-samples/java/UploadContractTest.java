// SPDX-License-Identifier: MIT
package showcase;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Set;

public final class UploadContractTest {
    private static int cases;
    private static final Set<String> FIELDS = Set.of("description");

    private static UploadContract.FilePart validate(
            Map<String, List<UploadContract.FilePart>> files, Map<String, List<String>> fields) {
        return UploadContract.requireSingleFile(files, fields, FIELDS, 100);
    }

    private static Map<String, List<UploadContract.FilePart>> file(String name, long size) {
        return Map.of("file", List.of(new UploadContract.FilePart(name, size)));
    }

    private static void check(String name, Runnable test) {
        try { test.run(); cases++; }
        catch (AssertionError error) { throw new AssertionError(name, error); }
    }

    private static void rejected(Runnable call) {
        try { call.run(); }
        catch (UploadContract.InvalidUpload expected) { return; }
        throw new AssertionError("Expected upload rejection");
    }

    public static void main(String[] args) {
        check("one file and permitted field", () -> {
            var result = validate(file("clip.mp4", 10), Map.of("description", List.of("Example")));
            if (!result.displayName().equals("clip.mp4")) throw new AssertionError();
        });
        check("missing file", () -> rejected(() -> validate(Map.of(), Map.of())));
        check("duplicate expected file", () -> rejected(() -> validate(
                Map.of("file", List.of(new UploadContract.FilePart("a", 1),
                        new UploadContract.FilePart("b", 1))), Map.of())));
        check("unexpected file part", () -> rejected(() -> validate(
                Map.of("file", List.of(new UploadContract.FilePart("a", 1)),
                        "extra", List.of(new UploadContract.FilePart("b", 1))), Map.of())));
        check("empty file", () -> rejected(() -> validate(file("a", 0), Map.of())));
        check("negative size", () -> rejected(() -> validate(file("a", -1), Map.of())));
        check("oversized file", () -> rejected(() -> validate(file("a", 101), Map.of())));
        check("exact size boundary", () -> validate(file("a", 100), Map.of()));
        check("unexpected field", () -> rejected(() -> validate(file("a", 1),
                Map.of("unrecognized", List.of("x")))));
        check("repeated field", () -> rejected(() -> validate(file("a", 1),
                Map.of("description", List.of("a", "b")))));
        check("null part", () -> {
            var parts = new ArrayList<UploadContract.FilePart>(); parts.add(null);
            rejected(() -> validate(Map.of("file", parts), Map.of()));
        });
        check("path and control names", () -> {
            for (String name : List.of("../clip.mp4", "folder\\clip.mp4", "bad\nname")) {
                rejected(() -> validate(file(name, 1), Map.of()));
            }
        });
        check("missing name gets metadata default", () -> {
            if (!validate(file(null, 1), Map.of()).displayName().equals("upload")) {
                throw new AssertionError();
            }
        });
        System.out.println("UploadContractTest: " + cases + " cases passed");
    }
}
