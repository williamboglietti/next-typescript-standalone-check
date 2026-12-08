const example: { title: string; inStock: boolean } = { title: "Test desk lamp", inStock: true };

export default function Page() {
  return <main><h1>{example.title}</h1><p>{example.inStock ? "Available" : "Unavailable"}</p></main>;
}
