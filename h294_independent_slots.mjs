// H294 second-language skeptical check: independent JS original-slot enumeration.
// H292 only supplies immutable selected private response TABLES; all physical
// placement masses and payoff sums are independently implemented here.
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";

const D = 11875500;
const sizes = {
  4: [8, 8, 7, 7],
  5: [6, 6, 6, 6, 6],
  6: [5, 5, 5, 5, 5, 5]
};
const expected = {
  4: { total: 6458564, flip: [[1, 2, 1, 75264], [1, 2, 2, 70560]] },
  5: { total: 5397020, flip: [[0, 2, 2, 2700]] },
  6: { total: 4960100, flip: [[1, 2, 2, 600]] }
};
function choose(n, k) {
  if (k < 0 || k > n) return 0;
  let v = 1;
  for (let i = 1; i <= k; i++) v = v * (n-i+1) / i;
  assert(Number.isInteger(v));
  return v;
}
function partitions(total, seats) {
  if (seats === 1) return [[total]];
  const rows=[];
  for (let first=0; first<=total; first++) {
    for (const rest of partitions(total-first, seats-1))
      rows.push([first, ...rest]);
  }
  return rows;
}
function score(n, tables, replacement=null) {
  let weighted=0;
  for (const ones of partitions(3,n))
    for (const twos of partitions(3,n)) {
      let ways=1;
      for (let i=0; i<n; i++) {
        if (ones[i] + twos[i] > sizes[n][i]) { ways=0; break; }
        ways*=choose(sizes[n][i],ones[i])
             *choose(sizes[n][i]-ones[i],twos[i]);
      }
      if (!ways) continue;
      const choices=ones.map((a,i)=>{
        const key = '(' + a + ', ' + twos[i] + ')';
        if (replacement && i===replacement.seat && key===replacement.key)
          return 1;
        const action=tables[i][key];
        assert([0,1,2].includes(action));
        return action;
      });
      if (choices.filter(v=>v===1).length === 1
          && choices.filter(v=>v===2).length === 1) weighted+=ways;
    }
  return weighted;
}
for (const n of [4,5,6]) {
  const stdout=execFileSync("python",["h292_dual_opening.py", String(n)],
                            {encoding:"utf8", maxBuffer:1024*1024});
  const blob=JSON.parse(stdout.trim().replace(/^H292_EXACT /,""));
  assert.equal(blob.players,n);
  assert.equal(blob.denominator,D);
  const actual=score(n,blob.tables);
  assert.equal(actual,expected[n].total);
  assert.equal(actual,blob.both_count);
  for (const [seat,a,b,delta] of expected[n].flip) {
    const key='('+a+', '+b+')';
    assert.equal(blob.tables[seat][key],2);
    const counterfactual=score(n,blob.tables,{seat,key});
    assert.equal(actual-counterfactual,delta);
    console.log("H294_INDEPENDENT_SLOTS",
                JSON.stringify({players:n,seat,rank1_copies:a,
                  rank2_copies:b,exact_mass_delta:delta,denominator:D}));
  }
}
