export default function DeliveryTable({ deliveries }) {
  return (
    <section aria-labelledby="delivery-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="delivery-heading" className="mb-3 text-lg font-semibold">Delivery Management</h2>
      {deliveries.length === 0 ? (
        <p className="text-sm text-slate-400">No delivery missions yet. Run the simulation to generate a plan.</p>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full text-left text-sm">
            <caption className="sr-only">Delivery missions proposed by the Logistics Agent</caption>
            <thead className="text-slate-400">
              <tr>
                {["Delivery", "Vehicle", "Destination", "Supplies", "Route", "Status"].map((h) => (
                  <th key={h} scope="col" className="py-2 pr-4">{h}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {deliveries.map((d) => (
                <tr key={d.id} className="border-t border-slate-800">
                  <th scope="row" className="py-2 pr-4 font-medium">{d.id}</th>
                  <td className="py-2 pr-4">{d.vehicle}</td>
                  <td className="py-2 pr-4">{d.destination}</td>
                  <td className="py-2 pr-4">
                    Food {d.supplies.food} · Water {d.supplies.water} L · Medical {d.supplies.medical}
                  </td>
                  <td className="py-2 pr-4">{d.route}</td>
                  <td className="py-2">{d.status}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}