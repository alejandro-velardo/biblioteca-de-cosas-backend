## Entities

#### <u> User </u>

**Description:**  
Represents a registered user of the platform. Used for authentication and ownership of items.

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|--------------|--------------|
| `id` | Integer | Unique identifier for the user | Primary key |
| `name` | String | Full name of the user | Required |
| `email` | String | User’s email address | Must be unique |
| `password_hash` | String | Hashed password for authentication | Required (never returned in responses) |
| `created_at` | DateTime | Timestamp of registration | Auto-generated |
| `is_active` | Boolean | Whether the user’s account is active | Default: true |
| `role` | String | Optional role (e.g. `"admin"`, `"user"`) | Default: `"user"` |
| `points_balance` | Integer | Current balance of points | Default: 0 |


**Relationships:**
- Has many: `Item`
- Has many: `Loan`

**Notes:**
- Passwords are **stored as hashes**, not plain text.
- Use secure algorithms (e.g. **bcrypt** or **Argon2**) for hashing.
- The `password_hash` field should **never be exposed** through API responses.


#### <u> Item </u>

**Description:**  
Represents an object owned by a user, stored in the library.  
Each item can be borrowed by other users in exchange for points.  
Items are associated with a physical `Location`.

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|--------------|--------------|
| `id` | Integer | Unique identifier for the item | Primary key |
| `name` | String | Name of the item | Required |
| `description` | String | Short description of the item | Optional |
| `category_id` | Integer | Foreign key referencing Category | Required |
| `owner_id` | Integer | Foreign key referencing User | Required |
| `location_id` | Integer | Foreign key referencing Location | Optional |
| `is_available` | Boolean | Availability status | Default: true |
| `points_cost` | Integer | Number of points required to borrow this item | Default: 0 |

**Relationships:**
- Belongs to: `User` (owner)
- Belongs to: `Category`
- Belongs to: `Location`
- Has many: `Loan`

**Notes:**
- Items can only be borrowed if `is_available = true`.
- The `points_cost` determines how many points a borrower must spend to initiate a loan.
- Each item can be associated with a specific `Location` to enable physical tracking and pickup coordination.

#### <u> Location </u>

**Description:**  
Represents a physical location where items are stored or can be collected.

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|--------------|--------------|
| `id` | Integer | Unique identifier for the location | Primary key |
| `name` | String | Optional descriptive name (e.g., "Main Library", "Workshop") | Optional |
| `address` | String | Optional text address or description of the location | Optional |
| `latitude` | Float | Geographic latitude of the location | Required |
| `longitude` | Float | Geographic longitude of the location | Required |

**Relationships:**
- Has many: `Item`

**Notes:**
- Used to associate items with a specific place.
- Enables location-based features such as nearby search or pickup points.

#### <u> Category </u>

**Description:**  
Represents a classification for items (e.g., books, tools, electronics).

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|--------------|--------------|
| `id` | Integer | Unique identifier | Primary key |
| `name` | String | Category name | Must be unique |
| `description` | String | Optional description | Optional |

**Relationships:**
- Has many: `Item`

#### <u> Loan </u>

**Description:**  
Represents a lending record between two users.

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|--------------|--------------|
| `id` | Integer | Unique identifier | Primary key |
| `item_id` | Integer | Reference to the borrowed item | Required |
| `borrower_id` | Integer | User who borrows the item | Required |
| `start_date` | DateTime | When the loan begins | Required |
| `end_date` | DateTime | When the loan ends | Optional |
| `status` | String | Current loan status (`active`, `returned`, etc.) | Default: `active` |

**Relationships:**
- Belongs to: `Item`
- Belongs to: `User` (borrower)

#### <u> PointsTransaction </u>

**Description:**  
Represents a change in a user’s point balance (earning, spending, or penalty).

**Fields:**
| Field | Type | Description | Constraints |
|--------|------|-------------|--------------|
| `id` | Integer | Unique identifier | Primary key |
| `user_id` | Integer | Reference to the affected user | Required |
| `change` | Integer | Amount of points added (positive) or removed (negative) | Required |
| `reason` | String | Description of why the change occurred | Optional |
| `created_at` | DateTime | Timestamp of the transaction | Auto-generated |

**Relationships:**
- Belongs to: `User`

