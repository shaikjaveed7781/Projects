# Smart Parking Lot Management

## 📌 Project Overview
This project simulates a **Smart Parking Lot Management System** using Python.  
It uses **linked lists** to manage active parked cars and simulates **dynamic memory allocation** for parking slots.

## ⚙️ Tech Requirements
- **Linked List** → Stores currently parked cars dynamically.
- **Dynamic Memory Allocation** → Each parked car creates a new node.
- **Overflow Handling** → Denies entry when parking lot is full.

## 🛠 Features
1. **Park Car** → Adds a car into the parking lot if space is available.
2. **Exit Car** → Removes a car from the parking lot when it leaves.
3. **Display Parking** → Shows all currently parked cars.
4. **Available Slots** → Displays remaining parking capacity.

## ▶️ Example Run
```text
Car GJ01AB1234 parked successfully.
Car GJ01XY5678 parked successfully.

Currently Parked Cars:
- Car GJ01XY5678
- Car GJ01AB1234
Available slots: 1

Car GJ05LM4321 parked successfully.
Parking lot is full. Cannot park more cars.

Car GJ01XY5678 exited successfully.

Currently Parked Cars:
- Car GJ05LM4321
- Car GJ01AB1234
Available slots: 1
