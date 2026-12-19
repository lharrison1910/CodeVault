export class BaseApi {

    private readonly baseurl = ""

    async get(url: string) {
        return fetch(`${this.baseurl}/${url}`).then((res) => res.json())
    }
}