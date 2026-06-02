# INVENTORY BUDDY
#### Video Demo:  [video](https://youtu.be/ui2kyc9vYiY)


-	[Description](#description)
-	[Core System Logic & Operations](#core-system-logic--operations)
-	[1. Data Integrity & Input Validation](#1-data-integrity--input-validation)
-	[2. Advanced Search & Consult Functionality](#2-advanced-search--consult-functionality)
-	[3. Transactional Logic](#3-transactional-Logic)
-	[4. Shrinkage Control: Mark Inventory Lost](#4-shrinkage-control-mark-inventory-lost)
-	[Technical Implementation Details](#technical-implementation-details)


## Description
This Python-based application is a comprehensive inventory management solution tailored for Small and Medium Enterprises (SMEs). Developed from the perspective of an **Industrial Engineer**, the program addresses the critical need for precise stock control, supply chain transparency, and data-driven warehouse management. The system provides granular control over product lifecycles—tracking items from the moment they are ordered until they are sold or marked as lost.

## Core System Logic & Operations
The program is built using **Object-Oriented Programming (OOP)** principles, centered around a robust Product class. This architecture allows the system to treat every item as a unique entity with its own metadata—such as physical dimensions, reference IDs, and real-time status.

### 1. Data Integrity & Input Validation
The primary focus of the system's "working" is the prevention of human error. Using the re (Regular Expressions) library, the program validates most of the strings and numerical input. For example, Reference IDs are checked for specific patterns, and dimensions are validated as positive ints. This ensures that the **Data Integrity** of the inventory remains uncompromised, avoiding the common "garbage in, garbage out" problem in database management.

### 2. Advanced Search & Consult Functionality
It performs a multi-parameter search, allowing users to filter by Name, Reference, or Current State.
-**Volumetric Analysis:** A standout technical feature is the space-calculation logic. The system uses the dimensions assigned in the Product class to calculate the total physical volume occupied by the current stock.
-**Formatted Visualization:** Using the tabulate library, the program transforms raw object data into clean, professional tables for the user interface.
-**Portability:** If the user desires, the user could download the information he found in his consult and parse their attributes into a structured **Comma Separated Values (.csv)**file.

### 3. Transactional Logic
The program manages the flow of goods through two distinct transactional modules:
-**Outbound Sales:** When registering a sale, the system doesn't just subtract numbers; it performs a logical check. It validates that the requested units exist in the "In-Stock" state. If a user attempts to sell more than is available, the system triggers a validation exception, preventing negative inventory.
-**Inbound Orders:** The "Register Order" feature handles items that are "In-Transit." These are stored within the system as future stock, allowing managers to see what is arriving and when it will be available for sale.

### 4. Shrinkage Control: Mark Inventory Lost
In real-world engineering, **Inventory Shrinkage** is a major cost. This program accounts for this by allowing users to mark products as "Lost" from two sources: current stock or incoming orders.

---
## Technical Implementation Details

- **Libraries Used:** tabulate (for UI), re (for validation) and csv (for data export).

- **Error Handling:** The system utilizes nested **try-except** blocks to catch invalid inputs (like entering text into a price field) without crashing the program, ensuring high System Reliability.

- **Memory Management:** Products are managed in a central list of objects, allowing for efficient iteration during search and export operations.

- **Structure**: The program is organized into five main modules: Consult, Register a Sale, Add a Product, Register an Order, and Mark Inventory Lost. These modules deploy different options based on specific inventory logic. For instance, when adding a product, the system first verifies if the reference ID already exists. This allows the user to either initialize a new record or reuse historical information from a product registered in the past, ensuring data consistency and streamlining the entry process.
