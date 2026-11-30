// SPDX-License-Identifier: MIT
package showcase;

import static showcase.JobProgress.Stage.*;
import static showcase.JobProgress.State.*;

public final class JobProgressTest {
    private static int cases;
    private static JobProgress.Snapshot at(JobProgress.State state, JobProgress.Stage stage, int value) {
        return new JobProgress.Snapshot(state, stage, value);
    }
    private static void check(String name, Runnable test) {
        try { test.run(); cases++; }
        catch (AssertionError error) { throw new AssertionError(name, error); }
    }
    private static void rejected(Runnable call) {
        try { call.run(); }
        catch (IllegalStateException | IllegalArgumentException expected) { return; }
        throw new AssertionError("Expected invalid update rejection");
    }
    public static void main(String[] args) {
        check("valid lifecycle", () -> {
            var current = at(QUEUED, PREPARE, 0);
            current = JobProgress.apply(current, at(RUNNING, WORK, 30));
            current = JobProgress.apply(current, at(RUNNING, FINALIZE, 90));
            current = JobProgress.apply(current, at(COMPLETED, FINALIZE, 100));
            if (current.state() != COMPLETED) throw new AssertionError();
        });
        check("equal progress is allowed", () ->
                JobProgress.apply(at(RUNNING, WORK, 30), at(RUNNING, WORK, 30)));
        check("backward progress rejected", () -> rejected(() ->
                JobProgress.apply(at(RUNNING, WORK, 30), at(RUNNING, WORK, 29))));
        check("completion requires current finalizing stage", () -> rejected(() ->
                JobProgress.apply(at(RUNNING, WORK, 80), at(COMPLETED, FINALIZE, 100))));
        check("completion cannot bypass running", () -> rejected(() ->
                JobProgress.apply(at(QUEUED, PREPARE, 0), at(COMPLETED, FINALIZE, 100))));
        check("exact terminal repeat is idempotent", () -> {
            var done = at(COMPLETED, FINALIZE, 100);
            if (JobProgress.apply(done, at(COMPLETED, FINALIZE, 100)) != done) {
                throw new AssertionError();
            }
        });
        check("terminal state cannot be rewritten", () -> rejected(() ->
                JobProgress.apply(at(COMPLETED, FINALIZE, 100), at(FAILED, FINALIZE, 100))));
        check("failed state stays terminal", () -> rejected(() ->
                JobProgress.apply(at(FAILED, WORK, 40), at(RUNNING, WORK, 40))));
        check("invalid percentages rejected", () -> {
            rejected(() -> at(RUNNING, WORK, -1));
            rejected(() -> at(RUNNING, WORK, 101));
        });
        check("malformed completed snapshot rejected", () -> rejected(() -> at(COMPLETED, WORK, 100)));
        System.out.println("JobProgressTest: " + cases + " cases passed");
    }
}
