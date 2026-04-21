nr, nc = r + dd[d][0], r + dd[d][1]
if 0 <= nr < N and 0<= nc < N and ARR[nr][nc] not in cur:
    solve(nr, nc, d, cur + [ARR[nr][nc]])

nr, nc = r + dd[d+1][0], r + dd[d+1][1]
if 0 <= nr < N and 0<= nc < N and ARR[nr][nc] not in cur:
    solve(nr, nc, d+1, cur + [ARR[nr][nc]])