#!/usr/bin/python3
import sys
import cups


def test_get_jobs (printer):
    # Cancel a held job to get a retained document without printing it.
    conn = cups.Connection ()
    job_id = conn.printFile (printer, __file__, "getJobs test",
                             {"job-hold-until": "indefinite"})
    try:
        conn.cancelJob (job_id)
        assert conn.getJobAttributes (job_id)["job-preserved"] is True
        for attrs in (["job-preserved"], ["job-id", "job-preserved"]):
            requested = attrs.copy ()
            jobs = conn.getJobs (which_jobs="completed",
                                 requested_attributes=requested)
            assert requested == attrs
            assert "job-id" not in jobs[job_id]
            assert jobs[job_id]["job-preserved"] is True
    finally:
        conn.cancelJob (job_id, purge_job=True)


if __name__ == "__main__":
    if len (sys.argv) != 2:
        sys.exit ("Usage: python3 test-getjobs.py TEST_QUEUE")
    test_get_jobs (sys.argv[1])
