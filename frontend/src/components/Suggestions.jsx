const suggestions = [
  "Show all customers",
  "Show Bangalore customers",
  "Show Bob details",
  "Count customers",
  "Show Delhi customers"
];

export default function Suggestions({ setQuery }) {
  return (
    <div className="suggestions">
      {suggestions.map((item, index) => (
        <button key={index} onClick={() => setQuery(item)}>
          {item}
        </button>
      ))}
    </div>
  );
}