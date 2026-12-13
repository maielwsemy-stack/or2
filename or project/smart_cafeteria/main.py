print("Program is starting...")

try:
    import interface

    print("Interface imported successfully!")

    interface.run_app()

    print("Program finished.")

except Exception as e:
    print("ERROR:", e)

finally:
    input("Press Enter to close...")