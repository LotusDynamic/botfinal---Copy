import openpyxl
import os

class ExcelMaker:
    def __init__(self):
        pass

    def readlines(self):
        _Inquiry_log = os.path.join("log", "Inquiry.log")
        lines = []
        with open(_Inquiry_log, "r") as f:
            for line in f:
                line = line.strip()
                print(line)  # always print the line
                if line:     # keep non-empty lines
                    lines.append(line)
        return lines

    def make_excel(self):
        lines = self.readlines()
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "inquiries"

        # Headers
        ws.append(["Date", "Time", "Phone Number", "Display Name", "Category", "Subject"])

        # Parse lines
        for line in lines:
            parts = line.strip("# ").split(" -- ")
            date, time, phone, display_name, category, subject = "", "", "", "", "", ""

            # Date and time
            if len(parts) >= 1:
                date_time = parts[0].split()
                if len(date_time) >= 2:
                    date, time = date_time[0], date_time[1]
                elif len(date_time) == 1:
                    date = date_time[0]

            # Phone number
            if len(parts) >= 2:
                phone = parts[1]

            # Display name and category/subject
            if len(parts) >= 3:
                if parts[2].startswith("(") and ")" in parts[2]:
                    # Extract display name
                    display_name = parts[2].strip("()")
                    # Category/subject comes next
                    if len(parts) >= 4:
                        category_subject = parts[3].split(" - ", 1)
                        category = category_subject[0]
                        if len(category_subject) > 1:
                            subject = category_subject[1]
                else:
                    # No display name, treat as category/subject
                    category_subject = parts[2].split(" - ", 1)
                    category = category_subject[0]
                    if len(category_subject) > 1:
                        subject = category_subject[1]

            # Append row
            ws.append([date, time, phone, display_name, category, subject])

        path = os.path.join("log", "inquiry.xlsx")
        wb.save(path)
        return path




# em = ExcelMaker()
# lines = em.readlines()
# em.make_excel(lines)