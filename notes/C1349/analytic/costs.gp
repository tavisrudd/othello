\\ Read from the Othello repository root.
read("notes/C1349/scan/model.gp");
default(realprecision, 19);

screen(u) = {
  my(z = parameter(u), E = ellminimalmodel(curve(z)), L = lfunsympow(E, 5));
  my(value_cost = lfuncost(L, [3, 0, 0]));
  my(second_cost = lfuncost(L, [3, 0, 0], 2));
  if(L[4] != 6 || abs(L[6]) != 1 || denominator(E.j) == 1,
    error("expected weight-six functional equation, known sign, and non-CM"));
  [z, ellglobalred(E)[1], L[5], L[6], value_cost[1], second_cost[1], E[1..5]];
};

check_pair(u) = {
  my(left = screen(u), right = screen(27/u));
  if(left[2..6] != right[2..6], error("reciprocal pair disagrees"));
};

if(screen(7)[7] != [0, -1, 0, -77, 289], error("seed twist disagrees"));
foreach([7, 4, 9/5, 3/2, 3, 5], u, check_pair(u));
print("u\tz\telliptic_conductor\tsym5_conductor\tsym5_sign\tvalue_terms\tthrough_second_derivative_terms\tminimal_model");
{
foreach([7, 4, 9/5, 3/2, 18, 3, 9, 5, 27/5], u,
  print(u, "\t", strjoin(apply(x -> Str(x), screen(u)), "\t")));
}
quit;
