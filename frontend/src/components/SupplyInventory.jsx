import { CircleCheck, TriangleAlert } from "lucide-react";
import { villages, warehouses } from "../data/mockData";

const RESOURCES = [
  { key: "food", label: "Food packets" },
  { key: "water", label: "Drinking water (L)" },
  { key: "medical", label: "Medical kits" },
];

const sum = (items, pick) => items.reduce((total, item) => total + pick(item), 0);

export default function SupplyInventory() {
  return (
    <section aria-labelledby="inventory-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="inventory-heading" className="mb-3 text-lg font-semibold">Supply Inventory</h2>

      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <caption className="sr-only">Supplies needed versus available across all warehouses</caption>
          <thead className="text-slate-400">
            <tr>
              <th scope="col" className="py-2 pr-4">Resource</th>
              <th scope="col" className="py-2 pr-4">Needed</th>
              <th scope="col" className="py-2 pr-4">Available</th>
              <th scope="col" className="py-2">Status</th>
            </tr>
          </thead>
          <tbody>
            {RESOURCES.map(({ key, label }) => {
              const needed = sum(villages, (v) => v.needs[key]);
              const available = sum(warehouses, (w) => w.stock[key]);
              const gap = needed - available;
              return (
                <tr key={key} className="border-t border-slate-800">
                  <th scope="row" className="py-2 pr-4 font-medium">{label}</th>
                  <td className="py-2 pr-4">{needed.toLocaleString()}</td>
                  <td className="py-2 pr-4">{available.toLocaleString()}</td>
                  <td className="py-2">
                    {gap > 0 ? (
                      <span className="inline-flex items-center gap-1 text-orange-300">
                        <TriangleAlert className="h-4 w-4" aria-hidden="true" />
                        Shortage of {gap.toLocaleString()}
                      </span>
                    ) : (
                      <span className="inline-flex items-center gap-1 text-green-300">
                        <CircleCheck className="h-4 w-4" aria-hidden="true" />
                        Sufficient
                      </span>
                    )}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      <h3 className="mb-2 mt-5 text-sm font-semibold text-slate-300">Stock by warehouse</h3>
      <ul className="grid gap-3 sm:grid-cols-2">
        {warehouses.map((w) => (
          <li key={w.id} className="rounded border border-slate-800 p-3 text-sm">
            <p className="font-medium">{w.name}</p>
            <p className="text-slate-400">
              Food {w.stock.food} · Water {w.stock.water} L · Medical {w.stock.medical}
            </p>
          </li>
        ))}
      </ul>
    </section>
  );
}