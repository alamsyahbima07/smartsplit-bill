from dataclasses import asdict, dataclass, field
import pandas as pd
from modules.data.base import IDGenerator



### 1. ID Generators
class AssignedItemIDGenerator(IDGenerator):
    """Generator for item assignment data ID."""
    pass

class ParticipantIDGenerator(IDGenerator):
    """Generator participant ID."""
    pass

class ItemIDGenerator(IDGenerator):
    """Generator for item ID in the receipt."""
    pass

### 2. Receipt Data (Dasar)
@dataclass
class ItemData:
    """Item data from the receipt."""
    name: str
    count: int
    total_price: float
    id: int = field(default_factory=ItemIDGenerator.get)

    @property
    def unit_price(self) -> float:
        return self.total_price / self.count

@dataclass
class ReceiptData:
    """Receipt data from AI reading."""
    items: dict[int, ItemData]
    total: float

    @property
    def subtotal(self) -> float:
        return sum(item.total_price for item in self.items.values())

    def to_items_df(self) -> pd.DataFrame:
        return pd.DataFrame([asdict(item) for item in self.items.values()])

    @classmethod
    def from_items_df(cls, items_df: pd.DataFrame, total: float) -> "ReceiptData":
        items = [
            ItemData(name=row["name"], count=row["count"], total_price=row["total_price"])
            for _, row in items_df.iterrows()
        ]
        return cls(items={it.id: it for it in items}, total=total)

### 3. Assignment Data (Kompleks)
@dataclass
class AssignedItemData:
    """Class that handles item assignment."""
    item: ItemData
    assigned_count: int = 0
    id: int = field(default_factory=AssignedItemIDGenerator.get)

    def set_count(self, count: int) -> None:
        self.assigned_count = count

@dataclass
class ParticipantData:
    """Class that handles data about a participant."""
    name: str
    id: int = field(default_factory=ParticipantIDGenerator.get)

@dataclass
class GroupData:
    """Class that contains data about collection of participants."""
    participants: dict[int, ParticipantData] = field(default_factory=dict)

    def add(self, name: str) -> None:
        new_participant = ParticipantData(name=name)
        self.participants[new_participant.id] = new_participant

    def remove(self, participant_id: int) -> None:
        if participant_id in self.participants:
            self.participants.pop(participant_id)

    def __len__(self) -> int:
        return len(self.participants)

### 4. Split Manager
class SplitManager:
    """Class that handles item to participant assignment mechanism."""
    def __init__(self, group_data: GroupData, receipt_data: ReceiptData) -> None:
        self.group_data = group_data
        self.receipt_data = receipt_data
        self.participant_assignments: dict[int, list[AssignedItemData]] = {}

    @property
    def item_ids(self) -> list[int]:
        return [it.id for it in self.get_all_items()]

    def get_all_items(self) -> list[ItemData]:
        return list(self.receipt_data.items.values())

    def get_item(self, item_id: int) -> ItemData:
        return self.receipt_data.items[item_id]

    def get_all_participants(self) -> list[ParticipantData]:
        return list(self.group_data.participants.values())

    def remove_participant(self, participant_id: int) -> None:
        self.group_data.remove(participant_id)
        if participant_id in self.participant_assignments:
            self.participant_assignments.pop(participant_id)

    def get_items_assignment_total(self, item_id: int) -> int:
        total = 0
        for _, assigned_items in self.participant_assignments.items():
            total += sum(
                assigned_item.assigned_count
                for assigned_item in assigned_items
                if assigned_item.item.id == item_id
            )
        return total

    def get_participant_items_assignment_list(self, participant_id: int) -> list[AssignedItemData]:
        if participant_id not in self.participant_assignments:
            self.participant_assignments[participant_id] = []
        return self.participant_assignments[participant_id]

    def add_item_assignment(self, participant_id: int, item_id: int) -> None:
        participant_items = self.get_participant_items_assignment_list(participant_id)
        participant_items.append(
            AssignedItemData(self.get_item(item_id), assigned_count=1)
        )

    def remove_items_assignment(self, participant_id: int, item_idxs: list[int]) -> None:
        participant_items = self.get_participant_items_assignment_list(participant_id)
        for idx in item_idxs:
            participant_items.pop(idx)






#### Receipt Data

class ItemIDGenerator(IDGenerator):
    """Generator for item ID in the receipt."""

    pass


@dataclass
class ItemData:
    """Item data from the receipt."""

    name: str
    count: int
    total_price: float

    id: int = field(default_factory=ItemIDGenerator.get)

    @property
    def unit_price(self) -> float:
        """Get unit price of the item.

        Returns:
            float: item's unit price
        """
        return self.total_price / self.count


@dataclass
class ReceiptData:
    """Receipt data from AI reading."""

    items: dict[int, ItemData]
    total: float

    @property
    def subtotal(self) -> float:
        """Subtotal of the receipt.

        Which is sum of all items total price.
        """
        return sum(item.total_price for item in self.items.values())

    def to_items_df(self) -> pd.DataFrame:
        """Convert data to pandas DataFrame.

        Returns:
            pd.DataFrame: data as DataFrame
        """
        return pd.DataFrame([asdict(item) for item in self.items.values()])

    @classmethod
    def from_items_df(cls, items_df: pd.DataFrame, total: float) -> "ReceiptData":
        """Build this data from a DataFrame.

        Expected columns are "name", "count", and "total_price".

        Args:
            items_df (pd.DataFrame): DataFrame to be converted
            total (float): total price of the receipt, after tax, discount, etc.

        Returns:
            ReceiptData: parsed receipt data
        """
        items = [
            ItemData(
                name=row["name"],
                count=row["count"],
                total_price=row["total_price"],
            )
            for _, row in items_df.iterrows()
        ]
        return cls(items={it.id: it for it in items}, total=total)



