export function GET(): Response {
  return Response.json({ ok: true, mode: "synthetic" });
}
