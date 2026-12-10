HttpCode = 300
match HttpCode:
    case 100:
        print('Information')
    case 200:
        print("Success")
    case 300:
        print("Redirect")
    case 400:
        print("Bad Request")
    case 500:
        print("Internal Server Error")
    case _:
        print("Unknown status code")