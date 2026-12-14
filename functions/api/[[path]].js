export async function onRequest(context) {
  const url = new URL(context.request.url);
  const path = url.pathname.replace(/^\/api/, "");
  const target = "https://ekbkoonwhfwpworjoouq.supabase.co" + path + url.search;
  const headers = new Headers(context.request.headers);
  headers.delete("host");
  const res = await fetch(target, {
    method: context.request.method,
    headers: headers,
    body: ["GET","HEAD"].includes(context.request.method) ? null : context.request.body,
    redirect: "manual",
  });
  const outHeaders = new Headers(res.headers);
  outHeaders.set("Access-Control-Allow-Origin", "*");
  outHeaders.set("Access-Control-Allow-Methods", "GET, POST, PUT, PATCH, DELETE, OPTIONS");
  outHeaders.set("Access-Control-Allow-Headers", "*");
  return new Response(res.body, { status: res.status, headers: outHeaders });
}