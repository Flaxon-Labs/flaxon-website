# WebSocket API

## WebSocket

WebSocket connection handler.

### Constructor

```
WebSocket(
    scope: dict[str, Any],
    receive: Any,
    send: Any,
    manager: Any = None
)
````

### Properties

| Property      | Type             | Description                              |
| ------------- | ---------------- | ---------------------------------------- |
| `path_params` | `dict[str, Any]` | Path parameters                          |
| `state`       | `WebSocketState` | Connection state                         |
| `accepted`    | `bool`           | Whether the connection has been accepted |
| `closed`      | `bool`           | Whether the connection has been closed   |

---

## Methods

### accept

```python
async def accept(
    subprotocol: str | None = None,
    headers: list[tuple[bytes, bytes]] | None = None
) -> None
```

Accept the WebSocket connection.

---

### receive

```
async def receive() -> dict[str, Any]
```

Receive a WebSocket message.

---

### receive\_text

```
async def receive_text() -> str
```

Receive a text message.

---

### receive\_bytes

```
async def receive_bytes() -> bytes
```

Receive a binary message.

---

### receive\_json

```
async def receive_json() -> Any
```

Receive a JSON message.

---

### send\_text

```
async def send_text(value: str) -> None
```

Send a text message.

---

### send\_bytes

```
async def send_bytes(value: bytes) -> None
```

Send a binary message.

---

### send\_json

```
async def send_json(value: Any) -> None
```

Send a JSON message.

---

### close

```
async def close(code: int = 1000, reason: str = "") -> None
```

Close the WebSocket connection.

---

### join

```
async def join(room: str) -> None
```

Join a room.

---

### leave

```
async def leave(room: str) -> None
```

Leave a room.

---

### broadcast\_json

```
async def broadcast_json(room: str, value: Any) -> None
```

Broadcast JSON data to all connections in a room.

---

### broadcast\_text

```
async def broadcast_text(room: str, value: str) -> None
```

Broadcast text data to all connections in a room.

---

### iter\_json

```
def iter_json(self) -> AsyncIterator[Any]
```

Iterate over incoming JSON messages.

---

### iter\_text

```
def iter_text(self) -> AsyncIterator[str]
```

Iterate over incoming text messages.

---

## WebSocketManager

WebSocket connection manager for handling rooms and connected clients.

## Methods

### join

```
async def join(room: str, socket: WebSocket) -> None
```

Add a connection to a room.

---

### leave

```
async def leave(room: str, socket: WebSocket) -> None
```

Remove a connection from a room.

---

### leave\_all

```
async def leave_all(socket: WebSocket) -> None
```

Remove a connection from all rooms.

---

### broadcast\_text

```
async def broadcast_text(room: str, message: str) -> None
```

Broadcast a text message.

---

### broadcast\_json

```
async def broadcast_json(room: str, data: Any) -> None
```

Broadcast JSON data.

---

### broadcast\_bytes

```
async def broadcast_bytes(room: str, data: bytes) -> None
```

Broadcast binary data.

---

### get\_room\_size

```
def get_room_size(room: str) -> int
```

Get the number of connections in a room.

---

### get\_rooms

```
def get_rooms() -> list[str]
```

Get all room names.

---

### get\_connection\_rooms

```
def get_connection_rooms(socket: WebSocket) -> list[str]
```

Get all rooms a connection belongs to.

---

### clear

```
def clear() -> None
```

Clear all rooms and connections.

---

## WebSocketDisconnect

WebSocket disconnect exception.

## Constructor

```
WebSocketDisconnect(
    code: int = 1000,
    reason: str = ""
)
```

## Attributes

| Attribute | Type | Description |
| --- | --- | --- |
| `code` | `int` | Close code |
| `reason` | `str` | Close reason |

---

## WebSocketState

WebSocket connection states.

| Value | Description |
| --- | --- |
| `CONNECTING` | Connecting |
| `CONNECTED` | Connected |
| `CLOSING` | Closing |
| `CLOSED` | Closed |

```
---

# Validation API

## Schema

Base schema class for data validation.

## Class Methods

### load

```python
@classmethod
def load(cls, data: Any) -> Schema
```

Load and validate data.

---

## Methods

### to\_dict

```
def to_dict(self) -> dict[str, Any]
```

Convert schema data into a dictionary.

---

### to\_json

```
def to_json(self) -> dict[str, Any]
```

Convert schema data into a JSON-serializable dictionary.

---

### validate

```
def validate(self) -> None
```

Validate schema data.

---

## Fields

## StrField

String validation field.

```
StrField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    min_length: int | None = None,
    max_length: int | None = None,
    strip: bool = True,
    pattern: str | None = None
)
```

---

## IntField

Integer validation field.

```
IntField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    minimum: int | None = None,
    maximum: int | None = None
)
```

---

## FloatField

Float validation field.

```
FloatField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    minimum: float | None = None,
    maximum: float | None = None
)
```

---

## BoolField

Boolean validation field.

```
BoolField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False
)
```

---

## ChoiceField

Choice validation field.

```
ChoiceField(
    choices: list[Any] | tuple[Any, ...] | set[Any],
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False
)
```

---

## EmailField

Email validation field.

```
EmailField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    min_length: int | None = None,
    max_length: int | None = None
)
```

---

## DateField

Date validation field.

```
DateField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    format: str = "%Y-%m-%d"
)
```

---

## DateTimeField

DateTime validation field.

```
DateTimeField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    format: str = "%Y-%m-%dT%H:%M:%S"
)
```

---

## DecimalField

Decimal validation field.

```
DecimalField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    minimum: Decimal | None = None,
    maximum: Decimal | None = None,
    places: int | None = None
)
```

---

## UUIDField

UUID validation field.

```
UUIDField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False
)
```

---

## ListField

List validation field.

```
ListField(
    item_field: Field | None = None,
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False,
    min_items: int | None = None,
    max_items: int | None = None
)
```

---

## NestedField

Nested schema validation field.

```
NestedField(
    schema_class: type[Schema],
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False
)
```

---

## AnyField

Accepts any value.

```
AnyField(
    *,
    required: bool = False,
    default: Any = None,
    nullable: bool = False
)
```

---

## Validators

## required\_validator

```
required_validator(
    value: Any,
    field: Any,
    message: str | None = None
) -> None
```

---

## length\_validator

```
length_validator(
    min_length: int | None = None,
    max_length: int | None = None
) -> Validator
```

---

## min\_validator

```
min_validator(min_value: Any) -> Validator
```

---

## max\_validator

```
max_validator(max_value: Any) -> Validator
```

---

## range\_validator

```
range_validator(
    min_value: Any,
    max_value: Any
) -> Validator
```

---

## email\_validator

```
email_validator() -> Validator
```

---

## url\_validator

```
url_validator() -> Validator
```

---

## pattern\_validator

```
pattern_validator(pattern: str) -> Validator
```

---

## and\_validators

```
and_validators(*validators: Validator) -> Validator
```

Combine validators using AND logic.

---

## or\_validators

```
or_validators(*validators: Validator) -> Validator
```

Combine validators using OR logic.

---

## custom\_validator

```
custom_validator(
    func: Callable[[Any, Any], None]
) -> Validator
```

Create a custom validator.

---

## Exceptions

## ValidationError

```
ValidationError(fields: dict[str, list[str]])
```

Raised when validation fails.

---

## FieldError

```
FieldError(message: str)
```

Raised when a field validation fails.

## Use this capability in a full-stack app

Flaxon serves Python APIs and Teloce interfaces in one project. Keep validation,
authorization and privileged operations on the server; components call those
endpoints and present their results. Follow the [full-stack lessons](../fullstack/index.html)
and [Teloce integration reference](teloce.html) to connect this capability
to pages, components and application modules.
