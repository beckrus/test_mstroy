"""
Нужно написать класс, который принимает в конструктор массив этих объектов и реализует 4 метода:
#  - getAll() Должен возвращать изначальный массив элементов.
#  - getItem(id) Принимает id элемента и возвращает сам объект элемента;
#  - getChildren(id) Принимает id элемента и возвращает массив элементов, являющихся дочерними для того элемента,
# чей id получен в аргументе. Если у элемента нет дочерних, то должен возвращаться пустой массив;
#  - getAllParents(id) Принимает id элемента и возвращает массив из цепочки родительских элементов,
# начиная от самого элемента, чей id был передан в аргументе и до корневого элемента,
# т.е. должен получиться путь элемента наверх дерева через цепочку родителей к корню дерева. Порядок элементов важен!

Требования: максимальное быстродействие, следовательно, минимальное количество обходов массива при операциях,
# в идеале, прямой доступ к элементам без поиска их в массиве.
#
"""
from collections import defaultdict
from typing import Any


class TreeStore:
    def __init__(self, items:list[dict[str, Any]]):
        self._items = items
        self._rel_map = {item['id']: item for item in items}
        self._p_map = self._build_parent_map()

    def _build_parent_map(self) -> dict:
        res = defaultdict(list)
        for item in self._items:
            if item['parent'] != "root":
                res[item['parent']].append(item)
        return res
    
    def getAll(self) -> list[dict]:
        return self._items
    
    def getItem(self, id: int) -> dict | None:
        return self._rel_map.get(id)

    def getChildren(self, id: int) -> list[dict]:
        """Возвращает только прямых потомков, по описанию именно это надо сделать"""
        return self._p_map.get(id, [])

    def getAllParents(self, id: int) -> list[dict]:
        """Возвращает все вышестоящие обьекты"""
        if id not in self._rel_map:
            raise ValueError(f'Item with id {id} not found')
        parents = []
        current = self._rel_map[id]
        while True:
            parent_id = current['parent']
            if parent_id == "root":
                break
            parent = self._rel_map.get(parent_id)
            if not parent:
                break
            parents.append(parent)
            current = parent
            
        return parents


items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]

ts = TreeStore(items)
assert ts.getAll() == items
assert ts.getItem(7) == {"id":7,"parent":4,"type":None}
assert ts.getChildren(1) ==  [{"id": 2, "parent": 1, "type": "test"},{"id": 3, "parent": 1, "type": "test"}]
assert ts.getChildren(4) ==  [{"id":7,"parent":4,"type":None},{"id":8,"parent":4,"type":None}]
assert ts.getChildren(7) == []
assert ts.getChildren(5) == []
assert ts.getAllParents(4) == [{'id': 2, 'parent': 1, 'type': 'test'}, {'id': 1, 'parent': 'root'}]
assert ts.getAllParents(7) == [{"id": 4, "parent": 2, "type": "test"}, {'id': 2, 'parent': 1, 'type': 'test'}, {'id': 1, 'parent': 'root'}]