"""Run every data job. One failing source never stops the others."""
import sys
import traceback

import fetch_competitors
import fetch_flexcar
import fetch_news
import fetch_recalls

JOBS = [("news", fetch_news.main), ("recalls", fetch_recalls.main), ("flexcar", fetch_flexcar.main), ("competitors", fetch_competitors.main)]


def main():
    succeeded = 0
    for name, job in JOBS:
        try:
            if job():
                succeeded += 1
        except Exception:  # noqa: BLE001
            print("%s: failed" % name)
            traceback.print_exc()
    print("%d of %d jobs updated" % (succeeded, len(JOBS)))
    # Fail the run only when nothing updated, so the Actions tab shows a red mark.
    return 0 if succeeded else 1


if __name__ == "__main__":
    sys.exit(main())
