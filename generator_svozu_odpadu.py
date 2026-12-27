from datetime import datetime, timedelta

import calendar_generator
from lokace_svozu import *
from streets import *

# od prosince 2026, aby kalendare obsahovaly i prelom roku (svozy 29. 12. a 30. 12. 2026)
date_start = datetime(2026, 12, 1)
date_end = datetime(2028, 1, 1)


def main():
    generator = calendar_generator.WasteCollectionCalendarGenerator(lokace_svozu_smes,
                                                                    lokace_svozu_plast,
                                                                    lokace_svozu_papir,
                                                                    lokace_svozu_bio)
    # csv soubor
    generator.generate_csv_file(
        all_streets['Lysa'] + mistni_casti, date_start, date_end)
    # ics soubory
    for location in all_streets['Lysa'] + mistni_casti:
        generator.generate_ical_file(
            location, "calendars", date_start, date_end)


if __name__ == "__main__":
    main()
