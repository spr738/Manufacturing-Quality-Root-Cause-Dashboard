"""Pareto summary of deterministic synthetic manufacturing defect records."""
from collections import Counter

def main():
    records=[("cell_A","weld",8),("cell_A","fit",4),("cell_B","weld",5),("cell_B","seal",7),("cell_C","electrical",6),("cell_C","fit",3),("cell_A","electrical",2),("cell_B","fit",2)]
    by_cause=Counter(); by_cell=Counter()
    for cell,cause,count in records: by_cause[cause]+=count; by_cell[cell]+=count
    total=sum(by_cause.values()); cumulative=0
    print(f"Synthetic defect events: {total}\nCause Pareto:")
    for cause,count in by_cause.most_common():
        cumulative+=count
        print(f"{cause:14s} {count:3d} ({100*count/total:5.1f}%) cumulative {100*cumulative/total:5.1f}%")
    print("\nBy production cell:")
    for cell,count in by_cell.most_common(): print(f"{cell}: {count}")
    print("\nNext step: validate with traceable real production records before drawing process conclusions.")
if __name__=="__main__":main()
