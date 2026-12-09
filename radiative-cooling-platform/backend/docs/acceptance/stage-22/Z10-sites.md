# Z10: custom site lifecycle (`kuwait-city`)

- Built-in id collision (`POST /weather/sites` with `id=dubai`): HTTP 409
- Create `kuwait-city`: HTTP 201, warnings `[]`
- Simulation (`2023-07-15T10:00`, 2 h): HTTP 200, average skin improvement `1.2872` C
- 1-month batch `24a080db-87b1-427c-978d-5e70456c1b7e`: status `completed`
- Archive `DELETE /weather/sites/kuwait-city`: HTTP 200; in `/sites`: `False`; in `/cities`: `False`
- Reload batch `24a080db-87b1-427c-978d-5e70456c1b7e` after archiving: HTTP 200 (`completed`)

**Verdict: PASSED**
