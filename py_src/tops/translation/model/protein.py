from typing import List, Iterator, Dict

from .chain import Chain
from .domain import Domain

class Protein:

    def __init__(self, id_string: str = ""):
        self.id = id_string.lower()
        self.chains: List[Chain] = []

    def __iter__(self) -> Iterator[Chain]:
        return iter(self.chains)

    def add_chain(self, chain: Chain):
        self.chains.append(chain)

    def to_tops_domain_strings(self, chain_domain_map: Dict[str, List[Domain]]) -> Dict[str, Dict[str, str]]:
        chain_domain_string_map = {}
        for chain in self.chains:
            # Original code uses a custom label method, replicating it here
            label = chain.label.strip() if chain.label.strip() else "0"
            chain_domain_string_map[label] = self._chain_to_tops_domain_strings(chain, chain_domain_map.get(label, []))
        return chain_domain_string_map

    def _chain_to_tops_domain_strings(self, chain: Chain, domains: List[Domain]) -> Dict[str, str]:
        if not domains:
            return {"0": chain.to_tops_string(Domain(0))}

        domain_strings = {}
        for domain in domains:
            domain_strings[domain.get_id()] = chain.to_tops_string(domain)
        return domain_strings

    def to_tops_chain_string_array(self) -> List[str]:
        return [chain.to_tops_string(Domain(0)) for chain in self.chains]

    def __str__(self):
        return "".join(map(str, self.chains))
