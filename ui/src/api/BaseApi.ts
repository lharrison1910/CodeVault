export class BaseApi {

    private readonly baseurl = "http://localhost:3000"

    async get(url:string){
        return fetch(`${this.baseurl}/${url}`).then((res) => res.json())
    }
}