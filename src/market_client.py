import requests
import json

class MarketClient:
    def __init__(self):
        self.url = "https://apps-rola.maxion.gg/api/mavis/graphql"
        self.headers = {
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/26.2 Safari/605.1.15",
            "x-chain-type": "mainnet",
            "Origin": "https://apps.maxion.gg",
            "Referer": "https://apps.maxion.gg/"
        }

    def get_card_prices(self, size=50):
        # Usando a query exata do seu navegador para garantir compatibilidade
        query = """
        query GetERC1155TokensList(
            $tokenAddress: String, $from: Int!, $size: Int!, $sort: SortBy, $auctionType: AuctionType, $criteria: [SearchCriteria!]
        ) {
            erc1155Tokens(
                tokenAddress: $tokenAddress, from: $from, size: $size, sort: $sort, auctionType: $auctionType, criteria: $criteria
            ) {
                results {
                    name
                    minPrice
                }
            }
        }
        """
        variables = {
            "from": 0,
            "size": size,
            "tokenAddress": "0x04c868c3f9be43e4297386276609d355bf0fc861",
            "sort": "IdDesc",
            "auctionType": "Sale",
            "criteria": [{"name": "Type", "values": ["Card"]}]
        }

        try:
            response = requests.post(self.url, json={"query": query, "variables": variables}, headers=self.headers)
            response.raise_for_status()
            
            data = response.json()
            
            # Verificação robusta para evitar o erro de 'NoneType'
            if not data or 'data' not in data or data['data'] is None:
                print("⚠️ Aviso: API retornou dados vazios ou erros.")
                if 'errors' in data:
                    print(f"Detalhes do erro: {data['errors']}")
                return {}

            results = data['data'].get('erc1155Tokens', {}).get('results', [])
            
            prices = {}
            for item in results:
                name = item.get('name')
                raw_price = item.get('minPrice')
                if name and raw_price:
                    # Convertendo de Wei para Unidade real
                    prices[name] = int(raw_price) / (10**18)
            return prices

        except Exception as e:
            print(f"❌ Erro ao buscar preços: {e}")
            return {}

if __name__ == "__main__":
    client = MarketClient()
    prices = client.get_card_prices(10)
    print(f"Sucesso! Encontradas {len(prices)} cartas.")
    for name, price in list(prices.items())[:5]:
        print(f"- {name}: {price:.2f}")