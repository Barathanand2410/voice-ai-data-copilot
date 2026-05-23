export default function ResultCard({ item }) {
  return (
    <div className="result-card">

      <div className="card-header">
        <h3>
          {item.name || "Customer"}
        </h3>
      </div>

      <div className="card-body">

        {Object.entries(item).map(
          ([key, value]) => (

            <div
              className="card-row"
              key={key}
            >
              <span className="label">
                {key}
              </span>

              <span className="value">
                {value}
              </span>
            </div>

          )
        )}

      </div>

    </div>
  );
}