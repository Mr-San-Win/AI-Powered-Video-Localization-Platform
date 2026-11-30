// SPDX-License-Identifier: MIT
package showcase;

import java.util.Objects;

/** Adapted immutable progress policy, not the production job/retry state machine. */
public final class JobProgress {
    private JobProgress() {}

    public enum State { QUEUED, RUNNING, FAILED, COMPLETED }
    public enum Stage { PREPARE, WORK, FINALIZE }

    public record Snapshot(State state, Stage stage, int percent) {
        public Snapshot {
            Objects.requireNonNull(state);
            Objects.requireNonNull(stage);
            if (percent < 0 || percent > 100) {
                throw new IllegalArgumentException("Progress must be between zero and one hundred");
            }
            if (state == State.COMPLETED && (stage != Stage.FINALIZE || percent != 100)) {
                throw new IllegalArgumentException("Completion requires finalization at one hundred");
            }
        }
    }

    /** Caller must already own the job and serialize updates transactionally. */
    public static Snapshot apply(Snapshot current, Snapshot update) {
        Objects.requireNonNull(current);
        Objects.requireNonNull(update);
        if (current.state() == State.COMPLETED || current.state() == State.FAILED) {
            if (current.equals(update)) return current; // Idempotent terminal delivery.
            throw new IllegalStateException("Terminal job state cannot change");
        }
        if (update.state() == State.QUEUED) {
            throw new IllegalStateException("A progress update cannot enqueue work");
        }
        if (update.percent() < current.percent()) {
            throw new IllegalStateException("Progress cannot move backwards");
        }
        if (update.state() == State.COMPLETED
                && (current.state() != State.RUNNING || current.stage() != Stage.FINALIZE)) {
            throw new IllegalStateException("Only a finalizing running job can complete");
        }
        return update;
    }
}
