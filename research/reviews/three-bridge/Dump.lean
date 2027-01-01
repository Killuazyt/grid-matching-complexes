import ColumnSum

namespace BridgeDump
open ColumnHandoff ColumnTables
open ThreeRanks (St)
open ThreeColumnData (positions)
open ColumnModels (family symbol)

def name : St → String
  | .J => "J7"
  | .U => "J3"
  | .D => "D"
  | .E => "E"
  | .G => "G"
  | .A k => s!"A{k}"
  | .B k => s!"B{k}"
  | .C k => s!"C{k}"

def part : Part → String
  | .spine => "S"
  | .first => "F"
  | .second => "T"

def role : Role → String
  | .X => "X"
  | .Y => "Y"
  | .Z => "Z"
  | .W => "W"
  | .B => "B"
  | .J => "J"
  | .Q => "Q"
  | .K => "K"
  | .M => "M"
  | .I => "I"

def block (b : ColumnBranches.Block) := s!"{name b.st} {b.shift} {if b.flip then 1 else 0}"

def display (s : St) : IO Unit := do
  IO.println s!"STATE {name s} {positions s} {role (op (family s))}"
  for (a,p) in copies s do
    IO.println s!"COPY {part a} {p} {block (dest s a)}"
  for k in keys (family s) do
    IO.println s!"KEY {k.out} {part k.side} {k.x}"
  for i in List.range (positions s) do
    for j in List.range (positions s) do
      let l := ConeCodes.layer s i j
      for c in l.cells do
        IO.println s!"CELL {i} {j} {c} {symbol (family s) c}"
      for a in l.arrows do
        IO.println s!"WIRE {role a.kind} {i} {a.row} {j} {a.col} {if a.neg then -1 else 1}"

def all : IO Unit := do
  for s in [St.J, .U, .D, .E, .G] do display s
  for i in List.range 13 ++ [34,35,36] do
    for s in [St.A i, .B i, .C i] do display s
  for n in List.range 11 do
    for a in iter n do
      IO.println s!"GRID {n} {block a}"

#eval all
end BridgeDump
