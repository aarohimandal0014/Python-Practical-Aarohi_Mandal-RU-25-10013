# Python-Practical-<Aarohi_Mandal>-<RU-25-10013>
Name - AAROHI MANDAL
ERP-ID - RU-25-10013

Unit_1
1.2 Accept a multi-word paragraph and a candidate password. Using string slicing and built-in string methods, generate a report showing: word/sentence count, character breakdown (uppercase, lowercase, digits, special symbols, spaces), palindrome words, reversed words, and a masked preview (e.g., email/phone masking). Evaluate the password against 5 security rules (length ≥ 10, mixed case, digit, symbol, no spaces) and assign a strength score out of 5.

1.3 Accept details for N students and store them as a nested tuple of tuples: (roll_no, name, (m1, m2, m3, m4)). Using tuple unpacking and loops, compute each student's total, percentage, and letter grade (A/B/C/D/F). Display the class topper, lowest scorer, subject-wise averages, count of students passing all subjects, and a ranked tuple of student names sorted by percentage using formatted output.

Unit_2
2.2 Create a menu-driven utility featuring: (a) recursive functions for Fibonacci sequence, factorial, and recursive list sum/binary search, (b) function demonstrations of default arguments, keyword arguments, and local vs. global scope tracking total operations executed, and (c) a data-transformation pipeline using lambda, filter(), and map() to clean negative numbers, extract events, and compute discounted/squared values on a user-supplied list.

2.3 Build a modular scientific calculator supporting arithmetic, power, square root, logarithm, and trigonometric operations using the math module. Implement comprehensive try-except-else-finally blocks handling ValueError, ZeroDivisionError, OverflowError, and a custom exception (e.g., NegativeSqrtError). Maintain an in-memory dictionary/list history of valid calculations and print an audit status in finally.

Unit_3
3.1 Design a BankAccount class with private balance (__balance), protected account number, transaction history list, and class variables tracking total accounts and bank interest rate. Implement deposit(), withdraw() (with overdraft protection), transfer() between two account objects, @classmethod to update interest rate, and @staticmethod to validate account numbers. Build an interactive CLI menu to manage multiple accounts.

3.2 Create a base class `Employee` with attributes (`emp_id`, `name`, `department`, `base_salary`) and methods `calculate_salary()` and `display_info()`. Derive three subclasses: `FullTimeEmployee` (adds HRA, DA, bonus), `PartTimeEmployee` (hourly rate × hours worked), and `Intern` (fixed stipend with attendance factor). Override methods appropriately, store mixed objects in a list, and generate a polymorphic monthly payroll report with total expenditure.

Unit_4
4.1 Generate a sample server log file (`server.log`) with at least 20 lines containing timestamps, severity levels (`INFO`, `WARNING`, `ERROR`), and messages. Using `with` statements and different file modes, parse the file to count total lines, words, characters, and each severity level; extract the top 5 most frequent words; write a formatted report to `report.txt`; and append an execution timestamp log to `audit.txt`.

4.3 Simulate a 30-day dataset of 4 stores/cities by creating a 1D NumPy array of 120 random values and reshaping it into a (30, 4) matrix (plus a (3, 10, 4) weekly view). Compute row-wise/column-wise statistics (sum, mean, std, argmax), extract specific week/store slices, use boolean indexing to isolate outliers above the 90th percentile, apply broadcasting to normalize/convert values (e.g., percentage share or tax), and replace invalid values with masked medians.

Unit_5
5.1 Create a Pandas DataFrame of at least 15 sales transactions (Order_ID, Date, Region, Category, Product, Units_Sold, Unit_Price) containing intentional missing values (NaN) and 2 duplicate rows. Remove duplicates, impute missing values using column median/mode, compute Total_Sales via Series arithmetic & data alignment, filter using loc / iloc, and produce grouped summaries (groupby + agg: sum, mean, count) by Region and Category along with describe().

5.2 Using a Pandas DataFrame of 20+ students across 5 subjects, compute subject averages, total scores, and grade categories (A/B/C/D/F). Generate and save three styled Matplotlib charts: (a) a grouped/colored Bar Chart comparing average marks per subject with value labels, (b) a Pie Chart displaying percentage grade distribution with exploded top slice, and (c) a Histogram showing the distribution of overall percentages. Include legends, grids, titles, and save each as a high-DPI .png.
