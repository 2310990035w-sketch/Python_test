import gurobipy as gp
from gurobipy import GRB


def main() -> None:
    model = gp.Model("gurobi_check")
    x = model.addVar(name="x", lb=0)
    y = model.addVar(name="y", lb=0)

    model.addConstr(x + 2 * y <= 4, name="capacity")
    model.setObjective(3 * x + 2 * y, GRB.MAXIMIZE)
    model.optimize()

    if model.Status == GRB.OPTIMAL:
        print(f"optimal objective: {model.ObjVal:g}")
        print(f"x={x.X:g}, y={y.X:g}")
    else:
        print(f"optimization ended with status {model.Status}")


if __name__ == "__main__":
    main()
