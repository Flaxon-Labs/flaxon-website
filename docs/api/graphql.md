# GraphQL API Reference

---

## Schema

```python
GraphQLSchema(self, query: ObjectType | None=None, mutation: ObjectType | None=None, subscription: ObjectType | None=None)
```

Graph qlschema implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/schema.py#L16)

Public methods and properties

#### `add_type`

```python
def add_type(self, type_obj: ObjectType) -> None
```

Add the type.

#### `get_type`

```python
def get_type(self, name: str) -> ObjectType | None
```

Return the type.

#### `get_types`

```python
def get_types(self) -> dict[str, ObjectType]
```

Return the types.

#### `add_directive`

```python
def add_directive(self, directive: Directive) -> None
```

Add the directive.

#### `get_directives`

```python
def get_directives(self) -> list[Directive]
```

Return the directives.

#### `resolver`

```python
def resolver(self) -> Resolver
```

Perform the resolver operation for graph qlschema.

#### `execute`

```python
async def execute(self, query: str, variables: dict[str, Any] | None=None, context: Any=None, operation_name: str | None=None) -> dict[str, Any]
```

Execute the supplied operation with its parameters.

#### `introspection`

```python
async def introspection(self) -> dict[str, Any]
```

Perform the introspection operation for graph qlschema.

---

## Types

## ObjectType

```python
ObjectType(self, name: str, fields: dict[str, Field], description: str | None=None)
```

Object type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L34)

Public methods and properties

#### `add_interface`

```python
def add_interface(self, interface: InterfaceType) -> None
```

Add the interface.

---

## InterfaceType

```python
InterfaceType(self, name: str, fields: dict[str, Field], description: str | None=None)
```

Interface type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L51)

---

## UnionType

```python
UnionType(self, name: str, types: list[ObjectType], description: str | None=None)
```

Union type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L64)

---

## InputObjectType

```python
InputObjectType(self, name: str, fields: dict[str, InputField], description: str | None=None)
```

Input object type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L73)

---

## Field

```python
Field(self, type_: Any, args: dict[str, Any] | None=None, resolver: Any=None)
```

Validate and convert field values.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L6)

Public methods and properties

#### `resolve`

```python
def resolve(self, parent: Any, args: dict[str, Any], context: Any, info: Any) -> Any
```

Perform the resolve operation for field.

---

## InputField

```python
InputField(self, type_: Any, default_value: Any=None)
```

Validate and convert input field values.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L26)

---

## GraphQL List Type

```python
List(self, type_: Any)
```

List implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L82)

---

## NonNull

```python
NonNull(self, type_: Any)
```

Non null implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L89)

---

## Scalar

```python
Scalar(self, name: str, description: str | None=None)
```

Scalar implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/types.py#L97)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> Any
```

Convert the supplied value into its serialized representation.

#### `parse_value`

```python
def parse_value(self, value: Any) -> Any
```

Parse the value.

#### `parse_literal`

```python
def parse_literal(self, value: Any) -> Any
```

Parse the literal.

#### `set_serialize`

```python
def set_serialize(self, func: Any) -> None
```

Set the serialize.

#### `set_parse_value`

```python
def set_parse_value(self, func: Any) -> None
```

Set the parse value.

#### `set_parse_literal`

```python
def set_parse_literal(self, func: Any) -> None
```

Set the parse literal.

---

## Scalars

```python
ID(self)
```

Id implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L12)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

```python
DateTime(self)
```

Date time implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L23)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

#### `parse_value`

```python
def parse_value(self, value: Any) -> datetime.datetime
```

Parse the value.

```python
Decimal(self)
```

Decimal implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L44)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

#### `parse_value`

```python
def parse_value(self, value: Any) -> decimal.Decimal
```

Parse the value.

```python
JSON(self)
```

Json implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L66)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> Any
```

Convert the supplied value into its serialized representation.

#### `parse_value`

```python
def parse_value(self, value: Any) -> Any
```

Parse the value.

#### `parse_literal`

```python
def parse_literal(self, value: Any) -> Any
```

Parse the literal.

```python
UUID(self)
```

Uuid implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L90)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

#### `parse_value`

```python
def parse_value(self, value: Any) -> Any
```

Parse the value.

```python
URL(self)
```

Url implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L109)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

```python
Email(self)
```

Email implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/scalars.py#L120)

Public methods and properties

#### `serialize`

```python
def serialize(self, value: Any) -> str
```

Convert the supplied value into its serialized representation.

---

## Resolver

```python
Resolver(self)
```

Resolver implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/resolver.py#L6)

Public methods and properties

#### `register`

```python
def register(self, type_name: str, field_name: str, resolver: Any) -> None
```

Perform the register operation for resolver.

#### `register_type_resolver`

```python
def register_type_resolver(self, type_name: str, resolver: Any) -> None
```

Register the type resolver.

#### `get`

```python
def get(self, type_name: str, field_name: str) -> Any
```

Retrieve the requested value using this object's configured behavior.

#### `get_type_resolver`

```python
def get_type_resolver(self, type_name: str) -> Any
```

Return the type resolver.

#### `resolve`

```python
async def resolve(self, type_name: str, field_name: str, parent: Any, args: dict[str, Any], context: Any, info: Any) -> Any
```

Perform the resolve operation for resolver.

---

## Directives

## Directive

```python
Directive(self, name: str, description: str | None=None, locations: list[str] | None=None, args: dict[str, Any] | None=None)
```

Directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/directives.py#L6)

Public methods and properties

#### `apply`

```python
def apply(self, context: Any, args: dict[str, Any]) -> bool
```

Perform the apply operation for directive.

---

## Built-in Directives

```python
SkipDirective(self)
```

Skip directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/directives.py#L26)

Public methods and properties

#### `apply`

```python
def apply(self, context: Any, args: dict[str, Any]) -> bool
```

Perform the apply operation for skip directive.

```python
IncludeDirective(self)
```

Include directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/directives.py#L42)

Public methods and properties

#### `apply`

```python
def apply(self, context: Any, args: dict[str, Any]) -> bool
```

Perform the apply operation for include directive.

```python
DeprecatedDirective(self)
```

Deprecated directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/directives.py#L59)

```python
DeferDirective(self)
```

Defer directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/directives.py#L77)

---

## Decorators

```python
def graphql_type(name: str, description: str | None=None) -> Any
```

Provide type behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/decorators.py#L9)

```python
def graphql_field(description: str | None=None) -> Any
```

Provide field behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/decorators.py#L20)

```python
def graphql_query(name: str | None=None, description: str | None=None) -> Any
```

Provide query behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/decorators.py#L31)

```python
def graphql_mutation(name: str | None=None, description: str | None=None) -> Any
```

Provide mutation behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/decorators.py#L47)

```python
def graphql_subscription(name: str | None=None, description: str | None=None) -> Any
```

Provide subscription behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/decorators.py#L63)

---

## Subscriptions

## SubscriptionManager

```python
SubscriptionManager(self, backend: Any=None)
```

Subscription manager implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/subscriptions/manager.py#L10)

Public methods and properties

#### `subscribe`

```python
async def subscribe(self, operation_id: str, context: Any, variables: dict[str, Any]) -> str
```

Register a subscription for the supplied event or operation.

#### `unsubscribe`

```python
async def unsubscribe(self, subscription_id: str) -> None
```

Remove the requested subscription.

#### `publish`

```python
async def publish(self, operation_id: str, data: Any) -> None
```

Perform the publish operation for subscription manager.

#### `next`

```python
async def next(self, subscription_id: str) -> Any
```

Perform the next operation for subscription manager.

#### `get_subscription_count`

```python
def get_subscription_count(self) -> int
```

Return the subscription count.

#### `get_subscriptions_by_operation`

```python
def get_subscriptions_by_operation(self, operation_id: str) -> list[str]
```

Return the subscriptions by operation.

---

## MemorySubscriptionBackend

```python
MemorySubscriptionBackend(self)
```

In-process subscription backend, matching RedisSubscriptionBackend's interface.

Suitable for single-process deployments or local development. For multi-process
or multi-server deployments, use RedisSubscriptionBackend instead so publishes
from one process reach subscribers connected to another.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/subscriptions/memory.py#L8)

Public methods and properties

#### `connect`

```python
async def connect(self) -> None
```

No-op: nothing to connect to for the in-memory backend.

#### `disconnect`

```python
async def disconnect(self) -> None
```

Release any pending queues.

#### `subscribe`

```python
async def subscribe(self, operation_id: str, context: Any, variables: dict[str, Any]) -> str
```

Register a subscription for the supplied event or operation.

#### `unsubscribe`

```python
async def unsubscribe(self, subscription_id: str) -> None
```

Remove the requested subscription.

#### `publish`

```python
async def publish(self, operation_id: str, data: Any) -> None
```

Perform the publish operation for memory subscription backend.

#### `next`

```python
async def next(self, subscription_id: str) -> Any
```

Perform the next operation for memory subscription backend.

---

## RedisSubscriptionBackend

```python
RedisSubscriptionBackend(self, redis_url: str='redis://localhost:6379/0', prefix: str='graphql:subscription')
```

Provide redis subscription storage for graphql operations.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/subscriptions/redis.py#L10)

Public methods and properties

#### `connect`

```python
async def connect(self) -> None
```

Open the configured connection.

#### `disconnect`

```python
async def disconnect(self) -> None
```

Close the configured connection.

#### `subscribe`

```python
async def subscribe(self, operation_id: str, context: Any, variables: dict[str, Any]) -> str
```

Register a subscription for the supplied event or operation.

#### `unsubscribe`

```python
async def unsubscribe(self, subscription_id: str) -> None
```

Remove the requested subscription.

#### `publish`

```python
async def publish(self, operation_id: str, data: Any) -> None
```

Perform the publish operation for redis subscription backend.

#### `next`

```python
async def next(self, subscription_id: str) -> Any
```

Perform the next operation for redis subscription backend.

---

## Middleware

```python
GraphQLMiddleware(self, app: Any)
```

Graph qlmiddleware implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/middleware.py#L9)

Public methods and properties

#### `add`

```python
def add(self, middleware: Any) -> None
```

Add the supplied item to this collection.

---

## Extensions

## ComplexityExtension

```python
ComplexityExtension(self, max_complexity: int=100, enabled: bool=True)
```

Complexity extension implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/extensions/complexity.py#L6)

Public methods and properties

#### `set_cost`

```python
def set_cost(self, field_name: str, cost: int) -> None
```

Set the cost.

#### `set_costs`

```python
def set_costs(self, costs: dict[str, int]) -> None
```

Set the costs.

#### `get_cost`

```python
def get_cost(self, field_name: str) -> int
```

Return the cost.

#### `calculate_complexity`

```python
def calculate_complexity(self, document: Any) -> int
```

Perform the calculate complexity operation for complexity extension.

#### `validate_complexity`

```python
def validate_complexity(self, document: Any) -> bool
```

Validate the complexity.

#### `before`

```python
async def before(self, context: dict[str, Any]) -> None
```

Perform the before operation for complexity extension.

#### `after`

```python
async def after(self, context: dict[str, Any], result: dict[str, Any]) -> None
```

Perform the after operation for complexity extension.

---

## DepthLimitExtension

```python
DepthLimitExtension(self, max_depth: int=10, enabled: bool=True)
```

Depth limit extension implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/extensions/depth_limit.py#L6)

Public methods and properties

#### `calculate_depth`

```python
def calculate_depth(self, document: Any) -> int
```

Perform the calculate depth operation for depth limit extension.

#### `validate_depth`

```python
def validate_depth(self, document: Any) -> bool
```

Validate the depth.

#### `before`

```python
async def before(self, context: dict[str, Any]) -> None
```

Perform the before operation for depth limit extension.

#### `after`

```python
async def after(self, context: dict[str, Any], result: dict[str, Any]) -> None
```

Perform the after operation for depth limit extension.

---

## PersistedQueriesExtension

```python
PersistedQueriesExtension(self, storage: dict[str, str] | None=None, enabled: bool=True)
```

Persisted queries extension implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/extensions/persisted_queries.py#L11)

Public methods and properties

#### `register`

```python
def register(self, query_hash: str, query: str) -> None
```

Perform the register operation for persisted queries extension.

#### `register_many`

```python
def register_many(self, queries: dict[str, str]) -> None
```

Register the many.

#### `get`

```python
def get(self, query_hash: str) -> str | None
```

Retrieve the requested value using this object's configured behavior.

#### `get_auto_hash`

```python
def get_auto_hash(self, query: str) -> str
```

Return the auto hash.

#### `resolve_persisted_query`

```python
def resolve_persisted_query(self, query_hash: str, query_text: str | None=None) -> str | None
```

Resolve the persisted query.

#### `save_persisted_query`

```python
def save_persisted_query(self, query_text: str) -> str
```

Save the persisted query.

#### `load_persisted_queries`

```python
def load_persisted_queries(self, file_path: str) -> None
```

Load the persisted queries.

#### `save_persisted_queries`

```python
def save_persisted_queries(self, file_path: str) -> None
```

Save the persisted queries.

#### `before`

```python
async def before(self, context: dict[str, Any]) -> None
```

Perform the before operation for persisted queries extension.

#### `after`

```python
async def after(self, context: dict[str, Any], result: dict[str, Any]) -> None
```

Perform the after operation for persisted queries extension.

---

## Playgrounds

## GraphiQL

```python
GraphiQLPlayground(self, endpoint: str='/graphql')
```

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/playground/__init__.py#L8)

Public methods and properties

#### `render`

```python
async def render(self, request: Request) -> HTMLResponse
```

---

## Altair

```python
AltairPlayground(self, endpoint: str='/graphql')
```

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/playground/__init__.py#L34)

Public methods and properties

#### `render`

```python
async def render(self, request: Request) -> HTMLResponse
```

---

## Utilities

```python
async def graphql(schema: Any, query: str, variables: dict[str, Any] | None=None, context: Any=None, operation_name: str | None=None) -> dict[str, Any]
```

Execute a GraphQL query against a schema. Shorthand for schema.execute(...).

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L8)

```python
def graphql_to_dict(obj: Any) -> dict[str, Any]
```

Provide to dict behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L22)

```python
def graphql_to_json(obj: Any) -> str
```

Provide to json behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L39)

```python
def graphql_format_error(message: str, line: int | None=None, column: int | None=None) -> dict[str, Any]
```

Provide format error behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L44)

```python
def graphql_is_valid_name(name: str) -> bool
```

Provide is valid name behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L52)

```python
def graphql_sanitize_name(name: str) -> str
```

Provide sanitize name behavior for GraphQL integration.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/utils.py#L57)

---

## Exceptions

## GraphQLError

```python
GraphQLError(self, message: str, locations: list[dict[str, int]] | None=None, path: list[str | int] | None=None)
```

Report a graph qlerror failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/exceptions.py#L8)

Public methods and properties

#### `to_dict`

```python
def to_dict(self) -> dict[str, Any]
```

Return a dictionary representation of the current value.

---

## GraphQL Exceptions

```python
GraphQLSyntaxError(self, message: str, line: int, column: int)
```

Report a graph qlsyntax failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/exceptions.py#L29)

```python
GraphQLValidationError(self, message: str)
```

Report a graph qlvalidation failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/exceptions.py#L39)

```python
GraphQLExecutionError(self, message: str)
```

Report a graph qlexecution failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/exceptions.py#L46)

```python
GraphQLTypeError(self, message: str)
```

Report a graph qltype failure.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/exceptions.py#L53)

---

## AST

```python
Document(self, definitions: list[Any])
```

Document implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L13)

```python
OperationDefinition(self, operation: str, name: Any=None, variable_definitions: list[Any] | None=None, directives: list[Any] | None=None, selection_set: Any=None)
```

Operation definition implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L21)

```python
SelectionSet(self, selections: list[Any])
```

Selection set implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L40)

```python
Field(self, name: Any, alias: Any=None, arguments: list[Any] | None=None, directives: list[Any] | None=None, selection_set: Any=None)
```

Validate and convert field values.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L48)

```python
FragmentSpread(self, name: Any, directives: list[Any] | None=None)
```

Fragment spread implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L67)

```python
InlineFragment(self, type_condition: Any=None, directives: list[Any] | None=None, selection_set: Any=None)
```

Inline fragment implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L76)

```python
FragmentDefinition(self, name: Any, type_condition: Any, directives: list[Any] | None=None, selection_set: Any=None)
```

Fragment definition implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L91)

```python
VariableDefinition(self, name: Any, type: Any, default_value: Any=None)
```

Variable definition implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L108)

```python
Variable(self, name: Any)
```

Variable implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L118)

```python
Name(self, value: str)
```

Name implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L126)

```python
Argument(self, name: Any, value: Any)
```

Argument implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L134)

```python
Directive(self, name: Any, arguments: list[Any] | None=None)
```

Directive implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L143)

```python
NamedType(self, name: Any)
```

Named type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L152)

```python
ListType(self, type: Any)
```

List type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L160)

```python
NonNullType(self, type: Any)
```

Non null type implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L168)

```python
IntValue(self, value: str)
```

Int value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L176)

```python
FloatValue(self, value: str)
```

Float value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L184)

```python
StringValue(self, value: str)
```

String value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L192)

```python
BooleanValue(self, value: bool)
```

Boolean value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L200)

```python
ListValue(self, values: list[Any])
```

List value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L208)

```python
ObjectValue(self, fields: list[Any])
```

Object value implementation for the graphql subsystem.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L216)

```python
ObjectField(self, name: Any, value: Any)
```

Validate and convert object field values.

[View implementation](https://github.com/aldanedev-create/flaxon/blob/8555c0d3d163239ad921b5655bb8469fc525b644/src/flaxon/graphql/ast.py#L224)

## Use this capability in a full-stack app

Flaxon serves Python APIs and Teloce interfaces in one project. Keep validation,
authorization and privileged operations on the server; components call those
endpoints and present their results. Follow the [full-stack lessons](../fullstack/index.html)
and [Teloce integration reference](teloce.html) to connect this capability
to pages, components and application modules.
