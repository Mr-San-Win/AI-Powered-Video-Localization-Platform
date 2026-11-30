// SPDX-License-Identifier: MIT
package showcase;

import java.util.List;
import java.util.Map;
import java.util.Set;

/** Adapted, framework-free upload admission example; not a media decoder. */
public final class UploadContract {
    private UploadContract() {}

    public record FilePart(String displayName, long sizeBytes) {}

    public static final class InvalidUpload extends IllegalArgumentException {
        private static final long serialVersionUID = 1L;
        public InvalidUpload(String message) { super(message); }
    }

    /** Validate every part before callers stage, probe or store any content. */
    public static FilePart requireSingleFile(
            Map<String, List<FilePart>> files,
            Map<String, List<String>> fields,
            Set<String> allowedFields,
            long maxBytes) {
        if (maxBytes <= 0 || allowedFields == null) {
            throw new IllegalArgumentException("Invalid upload policy");
        }
        if (files == null || files.size() != 1 || !files.containsKey("file")) {
            throw new InvalidUpload("Exactly one file part named 'file' is required");
        }
        List<FilePart> parts = files.get("file");
        if (parts == null || parts.size() != 1 || parts.getFirst() == null) {
            throw new InvalidUpload("Exactly one nonempty file is required");
        }
        if (fields == null) {
            throw new InvalidUpload("Invalid upload fields");
        }
        for (var field : fields.entrySet()) {
            if (!allowedFields.contains(field.getKey()) || field.getValue() == null
                    || field.getValue().size() != 1 || field.getValue().getFirst() == null) {
                throw new InvalidUpload("Unexpected or repeated upload field");
            }
        }
        FilePart file = parts.getFirst();
        if (file.sizeBytes() <= 0 || file.sizeBytes() > maxBytes) {
            throw new InvalidUpload("File size is outside the permitted range");
        }
        return new FilePart(displayName(file.displayName()), file.sizeBytes());
    }

    private static String displayName(String value) {
        if (value == null || value.isBlank()) return "upload";
        if (value.length() > 255 || value.contains("/") || value.contains("\\")
                || value.codePoints().anyMatch(Character::isISOControl)) {
            throw new InvalidUpload("Filename must not contain paths or control characters");
        }
        // Metadata only: never use this value as a server storage path.
        return value;
    }
}
