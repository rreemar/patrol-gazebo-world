import asyncio
import time
from mavsdk import System
from mavsdk.offboard import PositionNedYaw #الميسيشن مود يمشي على نقاط ثابته اما اوف بورد يسمح لي اتحكم بالمسار لحظيا واضيف ذكاء مستقبلا


ALTITUDE = -10.0


# =========================
# تحويل الإحداثيات
# =========================
def to_ned(x, y, home_x, home_y):
    return (x - home_x, y - home_y)


# =========================
# Evidence System
# =========================
def save_evidence(name, x, y):
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    with open("evidence_report.txt", "a") as f:
        f.write("\n====================\n")
        f.write(f"EVENT: {name}\n")
        f.write(f"TIME: {timestamp}\n")
        f.write(f"LOCATION (NED): {x:.2f}, {y:.2f}\n")

    print(f"📸 Evidence saved: {name}")


# =========================
# Hold Position (stable flight)
# =========================
async def hold(drone, x, y, z, duration=5):
    for _ in range(duration * 10):
        await drone.offboard.set_position_ned(
            PositionNedYaw(x, y, z, 0.0)
        )
        await asyncio.sleep(0.1)


# =========================
# GOTO
# =========================
async def goto(drone, x, y, z, name):
    print(f"\n→ Moving to: {name}")
    await hold(drone, x, y, z, 4)


# =========================
# MAIN
# =========================
async def main():

    drone = System()

    print("Connecting...")
    await drone.connect(system_address="udp://:14540")

    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Connected!")
            break

    print("Waiting GPS...")
    async for health in drone.telemetry.health():
        if health.is_global_position_ok:
            print("GPS Ready!")
            break

    print("Arming...")
    await drone.action.arm()

    print("Takeoff...")
    await drone.action.takeoff()
    await asyncio.sleep(8)

    # =========================
    # HOME reference
    # =========================
    HOME_X = 11.68
    HOME_Y = 8.13

    fuel_station = to_ned(3.69, 3.89, HOME_X, HOME_Y)
    car1 = to_ned(2.62, 0.91, HOME_X, HOME_Y)
    car_dan = to_ned(-7.96, -2.54, HOME_X, HOME_Y)

    # =========================
    # OFFBOARD START
    # =========================
    await drone.offboard.set_position_ned(
        PositionNedYaw(0.0, 0.0, ALTITUDE, 0.0)
    )

    await drone.offboard.start()

    # =========================
    # PATROL
    # =========================
    await goto(drone, *fuel_station, ALTITUDE, "Fuel Station")
    await goto(drone, *car1, ALTITUDE, "Car 1")

    print("\n⚠ Violation detected!")

    await goto(drone, *car_dan, ALTITUDE, "Violation Vehicle")

    # =========================
    # 📸 EVIDENCE COLLECTION
    # =========================
    print("\nCollecting evidence...")

    save_evidence("Illegal Parking Detected", car_dan[0], car_dan[1])

    await asyncio.sleep(5)

    # =========================
    # 🧠 SAFE RTL SEQUENCE
    # =========================
    print("\nStabilizing before RTL...")

    for _ in range(10):
        await drone.offboard.set_position_ned(
            PositionNedYaw(0.0, 0.0, ALTITUDE, 0.0)
        )
        await asyncio.sleep(0.1)

    await drone.offboard.stop()

    await asyncio.sleep(2)

    print("Returning to Launch...")

    await drone.action.return_to_launch()

    async for in_air in drone.telemetry.in_air():
        if not in_air:
            print("Landed safely!")
            break

    print("\nMission Completed ✔")


if __name__ == "__main__":
    asyncio.run(main())