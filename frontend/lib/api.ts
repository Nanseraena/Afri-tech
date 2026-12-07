const API_URL=process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000/api';
export async function api<T>(path:string,token?:string,init:RequestInit={}):Promise<T>{
 const response=await fetch(`${API_URL}${path}`,{...init,headers:{'Content-Type':'application/json',...(token?{Authorization:`Bearer ${token}`}:{}),...init.headers}});
 if(!response.ok)throw new Error(`API request failed (${response.status})`);
 return response.json() as Promise<T>;
}
