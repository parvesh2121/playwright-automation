from dataclasses import dataclass

from playwright.sync_api import Locator, Page


@dataclass(frozen=True)
class Selector:
    kind: str
    value: str
    name: str | None = None

    def resolve(self, page: Page) -> Locator:
        match self.kind:
            case "role":
                return page.get_by_role(self.value, name=self.name, exact=True)
            case "label":
                return page.get_by_label(self.value, exact=True)
            case "test_id":
                return page.get_by_test_id(self.value)
            case "placeholder":
                return page.get_by_placeholder(self.value, exact=True)
            case "text":
                return page.get_by_text(self.value, exact=True)
            case "id":
                return page.locator(f"id={self.value}")
            case "class":
                return page.locator(f"css=.{self.value}")
            case "css" | "xpath":
                return page.locator(f"{self.kind}={self.value}")
            case _:
                raise ValueError(f"Unknown selector type: {self.kind}")


@dataclass(frozen=True)
class Element:
    description: str
    primary: Selector
    alternatives: tuple[Selector, ...] = ()

    def locate(self, page: Page) -> Locator:
        """Alternatives are review candidates and never mask a broken primary."""
        return self.primary.resolve(page)
