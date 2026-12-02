# Normalisation Exercise: UNF to 3NF

## Aim
Convert an unnormalised student enrolment table into 1NF, 2NF and 3NF.

## Steps
| Form | Rule | Problem fixed |
|---|---|---|
| UNF | none | Several values in one cell |
| 1NF | Single values, no repeating groups | Courses stored in one cell |
| 2NF | No partial dependencies | StudentName and course details repeated |
| 3NF | No transitive dependencies | Office repeated for each course of an instructor |

## Dependencies found
- StudentID -> StudentName (partial dependency, removed in 2NF)
- CourseID -> CourseTitle, Instructor (partial dependency, removed in 2NF)
- CourseID -> Instructor -> Office (transitive dependency, removed in 3NF)

## Final tables
Student, Instructor, Course, Enrollment

## Tools
Python 3 (sqlite3) in VS Code

## Testing
- JOIN query rebuilds the original data with nothing lost
- Duplicate enrolment rejected by the composite primary key
- Unknown student rejected by the foreign key
- Instructor office updated in one row only

## Screenshots
(insert your screenshots here)

## Reflection
(write 3 to 4 sentences in your own words about what was difficult)