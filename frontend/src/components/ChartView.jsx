import {

  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
  ResponsiveContainer

} from "recharts";

function ChartView({ data }) {

  if (!data || data.length === 0) {

    return null;
  }

  // ==========================================
  // DETECT COLUMNS
  // ==========================================

  const keys = Object.keys(data[0]);

  let stringKey = null;

  let numberKey = null;

  keys.forEach((key) => {

    if (
      typeof data[0][key] === "string"
      && !stringKey
    ) {
      stringKey = key;
    }

    if (
      typeof data[0][key] === "number"
      && !numberKey
    ) {
      numberKey = key;
    }
  });

  // ==========================================
  // NO VALID CHART DATA
  // ==========================================

  if (!stringKey || !numberKey) {

    return null;
  }

  return (

    <div className="chart-box">

      <h3>
        📊 Analytics Chart
      </h3>

      <ResponsiveContainer
        width="100%"
        height={350}
      >

        <BarChart data={data}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey={stringKey} />

          <YAxis />

          <Tooltip />

          <Bar dataKey={numberKey} />

        </BarChart>

      </ResponsiveContainer>

    </div>
  );
}

export default ChartView;