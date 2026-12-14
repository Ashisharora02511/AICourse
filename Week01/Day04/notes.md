# Day 04 - Structured Output and Data Extraction Using Pydantic

## 1. Introduction

The objective of Day 04 was to understand how to extract
structured information from unstructured text using an LLM.

In previous days, I learned how to communicate with an LLM,
configure prompts and monitor token usage.

Today, I learned how to generate machine-readable JSON
responses and convert them into validated Python objects
using Pydantic.

## 2. Learning Objectives

- Understand unstructured and structured output.
- Understand Pydantic and BaseModel.
- Understand Python dictionary unpacking.
- Generate JSON Schema dynamically.
- Understand JSON mode in LLM APIs.
- Convert JSON strings into Python dictionaries.
- Validate LLM-generated data.
- Create Python objects from extracted information.

## 3. Technologies Used

- Python 3.11
- Groq API
- Groq Python SDK
- Pydantic v2
- Python JSON module
- python-dotenv
- uv

## 4. Business Use Case

### Customer Support Ticket Information Extraction

Customers can submit complaints in natural language.

The objective is to extract specific information from
a customer complaint and convert it into structured data.

### Input

```text
Hi, my name is Ashish Arora.
I have an iPhone which is not working at all.
My address is Delhi.
My email is abc@gmail.com.
My contact number is 9050000001.
```

### Required Information

- Customer name
- Email address
- Issue description

### Expected Output

```json
{
    "name": "Ashish Arora",
    "email": "abc@gmail.com",
    "issue": "iPhone is not working"
}
```

Although the customer provides an address and contact number,
the application only requests the fields defined in the
Ticket model.

The output above is illustrative. The exact issue description
may vary between LLM responses.

## 5. Unstructured vs Structured Output

### Unstructured Output

Unstructured output is information returned in free-text format.

Example:

```text
The customer's name is Ashish Arora.
His email address is abc@gmail.com.
He is facing an issue with his iPhone.
```

This format is easy for humans to understand but difficult
for applications to process automatically.

### Structured Output

Structured output represents information in a predefined format.

Example:

```json
{
    "name": "Ashish Arora",
    "email": "abc@gmail.com",
    "issue": "iPhone is not working"
}
```

### Comparison

| Feature | Unstructured Output | Structured Output |
|---|---|---|
| Format | Free text | Defined structure |
| Machine processing | Difficult | Easier |
| Field extraction | Additional parsing | Direct access |
| Data validation | Difficult | Possible |
| Database integration | Additional processing | Easier |
| API integration | Less predictable | More predictable |

## 6. What is Pydantic?

Pydantic is a Python library used for data validation,
parsing, serialization and schema generation using
Python type annotations.

It helps ensure that incoming data follows the expected
structure, data types and validation rules.

### Installation

```bash
uv pip install pydantic
```

## 7. What is BaseModel?

BaseModel is a base class provided by Pydantic.

By extending BaseModel, a Python class gains data
validation, parsing, serialization and schema generation
capabilities.

### Ticket Model

```python
from pydantic import BaseModel

class Ticket(BaseModel):
    name: str
    email: str
    issue: str
```

### Field Definitions

| Field | Data Type | Required |
|---|---|---|
| name | str | Yes |
| email | str | Yes |
| issue | str | Yes |

All three fields are required because no default values
have been defined.

## 8. Pydantic Independent Practical

Pydantic can validate data independently of an LLM.

```python
from pydantic import BaseModel, ValidationError

class Ticket(BaseModel):
    name: str
    email: str
    issue: str

data = {
    "name": "Ashish",
    "email": "abc@gmail.com",
    "issue": "Mobile not working"
}

try:
    ticket = Ticket(**data)

    print(ticket.name)
    print(ticket.email)
    print(ticket.issue)

except ValidationError as e:
    print(e)
```

### Expected Output

```text
Ashish
abc@gmail.com
Mobile not working
```

### Validation Scenarios

| Scenario | Expected Result |
|---|---|
| All required fields are present and valid | Object created |
| Email field is missing | ValidationError |
| Email contains an integer | ValidationError |
| Email contains an invalid email string | Accepted |
| Additional fields are present | Ignored by default |

The email field is defined as a string, so Pydantic does
not validate the actual email address format.

Additional validation rules are required for that purpose.

## 9. Understanding Dictionary Unpacking

The following statement creates a Ticket object:

```python
ticket = Ticket(**data)
```

The double asterisk operator unpacks dictionary entries
into keyword arguments.

Example:

```python
data = {
    "name": "Ashish",
    "email": "abc@gmail.com",
    "issue": "Mobile not working"
}
```

The following statements are equivalent:

```python
ticket = Ticket(**data)
```

```python
ticket = Ticket(
    name="Ashish",
    email="abc@gmail.com",
    issue="Mobile not working"
)
```

### Execution Flow

1. Python unpacks the dictionary.
2. Keyword arguments are passed to Ticket.
3. Pydantic validates required fields and data types.
4. A validated Ticket object is returned.
5. The object reference is assigned to the ticket variable.

Dictionary unpacking is a Python language feature,
not a Pydantic-specific feature.

## 10. Comparison with Java

Pydantic provides capabilities similar to a combination
of Java DTOs, Jackson and Bean Validation.

| Java | Python with Pydantic |
|---|---|
| DTO class | BaseModel |
| Map | Dictionary |
| Jackson ObjectMapper | Model parsing |
| Bean Validation | Pydantic validation |
| Getter methods | Direct attribute access |
| JSON Schema generation tools | model_json_schema() |

### Java Example

```java
Ticket ticket = objectMapper.convertValue(
    data, Ticket.class
);
```

### Python Example

```python
ticket = Ticket(**data)
```

Pydantic also performs validation during model creation.

## 11. What is JSON Schema?

JSON Schema is a standard used to describe the structure,
data types, required fields and validation rules of JSON data.

It acts as a data contract between different components
of an application.

In this project, JSON Schema is used to communicate the
expected output structure to the LLM.

## 12. Dynamic JSON Schema Generation

Pydantic can automatically generate JSON Schema from
a model definition.

```python
schema = Ticket.model_json_schema()
```

The returned schema is a Python dictionary.

To display it as formatted JSON:

```python
import json

print(json.dumps(schema, indent=4))
```

### Generated JSON Schema

```json
{
    "properties": {
        "name": {
            "title": "Name",
            "type": "string"
        },
        "email": {
            "title": "Email",
            "type": "string"
        },
        "issue": {
            "title": "Issue",
            "type": "string"
        }
    },
    "required": [
        "name",
        "email",
        "issue"
    ],
    "title": "Ticket",
    "type": "object"
}
```

### JSON Schema Properties

| Property | Purpose |
|---|---|
| properties | Defines available fields |
| type | Defines the expected data type |
| required | Defines mandatory fields |
| title | Provides a descriptive name |

### Benefits of Dynamic Schema Generation

- Avoids manually writing JSON Schema.
- Reduces duplication.
- Keeps the schema aligned with the Python model.
- Simplifies future model changes.
- Provides clear output instructions to the LLM.

If a new field is added to the Pydantic model, the
generated schema automatically reflects that change.

## 13. Providing JSON Schema to the LLM

The generated schema is included in the system prompt.

```python
schema = Ticket.model_json_schema()

system_prompt = f"""
Extract the required information from the customer ticket.

Return JSON according to the following schema:

{schema}
"""
```

The f-string inserts the generated schema into the prompt.

This helps the LLM understand:

- Which fields to extract.
- Expected field names.
- Expected data types.
- Required output structure.

Providing a schema in the prompt guides the model but
does not guarantee exact schema compliance.

## 14. What is JSON Mode?

JSON mode is an LLM API feature used to request responses
in valid JSON object format.

```python
response_format = {
    "type": "json_object"
}
```

The response format is passed to the Groq API:

```python
response = client.chat.completions.create(
    model=model,
    messages=messages,
    response_format=response_format
)
```

### Why JSON Mode is Required

Without JSON mode, the model may return explanatory text
along with JSON.

Example:

```text
Here is the extracted information:

{"name": "Ashish", "email": "abc@gmail.com"}

Thank you!
```

The additional text makes the complete response invalid JSON.

JSON mode provides additional control over the output format.

### Important Limitation

JSON mode does not enforce the exact business schema.

For example:

```json
{
    "customer_name": "Ashish",
    "problem": "Mobile not working"
}
```

This is valid JSON but does not match the Ticket model.

Therefore, application-level validation is still required.

## 15. JSON Deserialization

The LLM response content is received as a string.

```python
raw_json = response.choices[0].message.content
```

The json.loads() method converts the JSON string into
a Python object.

For a JSON object, the result is a Python dictionary.

```python
import json

data_file = json.loads(raw_json)
```

### Example

```python
raw_json = '{"name": "Ashish", "email": "abc@gmail.com"}'

data = json.loads(raw_json)

print(type(data))
print(data["name"])
```

### Expected Output

```text
<class 'dict'>
Ashish
```

If the input string is not valid JSON, json.loads()
can raise JSONDecodeError.

## 16. JSON Serialization vs Deserialization

| Method | Conversion |
|---|---|
| json.loads() | JSON string to Python object |
| json.dumps() | Python object to JSON string |

### Deserialization

```python
data = json.loads(raw_json)
```

### Serialization

```python
json_string = json.dumps(data)
```

In the Day 04 implementation, json.loads() is used to
deserialize the LLM-generated response.

## 17. Creating a Validated Ticket Object

After converting the JSON response into a dictionary,
the dictionary is passed to the Pydantic model.

```python
ticket = Ticket(**data_file)
```

Pydantic validates the data against the Ticket model.

After successful validation, individual fields can
be accessed directly.

```python
print(ticket.name)
print(ticket.email)
print(ticket.issue)
```

An alternative Pydantic v2 approach is:

```python
ticket = Ticket.model_validate_json(raw_json)
```

This combines JSON parsing and model validation.

The original Day 04 implementation uses json.loads()
followed by dictionary unpacking.

## 18. Important Pydantic Methods

| Method | Purpose |
|---|---|
| Ticket(**data) | Create a validated object |
| Ticket.model_validate(data) | Validate Python data |
| Ticket.model_validate_json(raw_json) | Parse and validate JSON |
| ticket.model_dump() | Convert object to dictionary |
| ticket.model_dump_json() | Convert object to JSON string |
| Ticket.model_json_schema() | Generate JSON Schema |

## 19. Complete Application Flow

```text
Customer Ticket (Unstructured Text)
                 |
                 v
        Pydantic Ticket Model
                 |
                 v
        Generate JSON Schema
                 |
                 v
       System Prompt + User Input
                 |
                 v
          Groq LLM API Call
              JSON Mode
                 |
                 v
          JSON String Response
                 |
                 v
             json.loads()
                 |
                 v
          Python Dictionary
                 |
                 v
           Ticket(**data)
                 |
                 v
         Pydantic Validation
                 |
                 v
         Validated Ticket Object
                 |
                 v
       Access Extracted Information
```

## 20. Responsibility of Each Component

| Component | Responsibility |
|---|---|
| BaseModel | Defines the application data model |
| model_json_schema() | Generates the data contract |
| System prompt | Provides extraction instructions |
| JSON mode | Controls the JSON response format |
| json.loads() | Deserializes the response |
| Ticket(**data) | Validates and creates the object |

These components solve different problems and work
together to process LLM-generated information.

## 21. Industry Use Cases

Structured information extraction is useful in:

- Customer support ticket processing.
- Resume parsing.
- Invoice information extraction.
- Email processing.
- Document information extraction.
- Automated form filling.
- Integration with backend microservices.

## 22. Production Considerations

Production applications should consider:

- Missing required fields.
- Incorrect data types.
- Invalid JSON responses.
- Hallucinated or incorrectly extracted information.
- Unexpected additional fields.
- API failures and timeouts.
- Sensitive customer information.
- Application-level validation.

Pydantic validates the data structure and configured rules.
It does not guarantee that extracted information is factually
correct or present in the original customer ticket.

Advanced validation, exception handling, retry mechanisms
and strict schema-based structured outputs will be
explored in future learning modules.

## 23. Interview Questions

### What is structured output in an LLM?

Structured output is information generated in a predefined,
machine-readable format that applications can process.

### What is Pydantic?

Pydantic is a Python library used for data validation,
parsing, serialization and schema generation.

### What is BaseModel?

BaseModel is a Pydantic base class that provides
model validation and serialization capabilities.

### What does Ticket(**data) do?

It unpacks dictionary entries into keyword arguments,
validates the data and creates a Ticket object.

### What is JSON Schema?

JSON Schema defines the expected structure, data types
and validation rules of JSON data.

### What is the difference between JSON Mode and JSON Schema?

JSON mode controls the response format.

JSON Schema describes the expected data structure.

Providing JSON Schema in a prompt does not enforce
exact schema compliance.

### Why do we need Pydantic if the LLM returns valid JSON?

Valid JSON does not necessarily contain the expected
fields, data types or business values.

Pydantic validates the received data against the
application's defined model.

### What happens if a required field is missing?

Pydantic raises a ValidationError.

### What is the difference between json.loads() and json.dumps()?

json.loads() converts a JSON string into a Python object.

json.dumps() converts a Python object into a JSON string.

## 24. Key Learnings

- LLM responses can be converted into structured data.
- Pydantic provides data validation using type annotations.
- JSON Schema can be generated dynamically.
- JSON mode helps control the response format.
- Valid JSON does not guarantee valid business data.
- Dictionary unpacking simplifies model creation.
- LLM-generated information should be validated before use.
- Structured output makes AI integration with backend
  applications easier.

---

**Day 04 Status:** Completed
