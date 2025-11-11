import flet as ft


def main(page: ft.Page):
    page.title = "Flet Navigation Assignment"
    page.horizontal_alignment = "center"
    page.vertical_alignment = "center"

    # ----------- NAVIGATION FUNCTIONS -----------
    def go_to_form_page(e):
        if not email_field.value or not password_field.value:
            page.snack_bar = ft.SnackBar(ft.Text("Please enter email and password!"), open=True)
            page.update()
            return
        page.go("/form")

    def go_to_login_page(e):
        page.go("/")

    def go_to_details_page(e):
        name = name_field.value
        dob = dob_picker.value
        gender = gender_dropdown.value
        address = address_field.value
        country = country_dropdown.value

        if not (name and dob and gender and address and country):
            page.snack_bar = ft.SnackBar(ft.Text("Please fill all fields!"), open=True)
            page.update()
            return

        # Set card info
        info_card.content = ft.Column([
            ft.Text(f"Name: {name}"),
            ft.Text(f"Date of Birth: {dob}"),
            ft.Text(f"Gender: {gender}"),
            ft.Text(f"Address: {address}"),
            ft.Text(f"Country: {country}")
        ])
        page.go("/details")

    # ----------- PAGE 1: LOGIN -----------
    email_field = ft.TextField(label="Email", width=300)
    password_field = ft.TextField(label="Password", password=True, can_reveal_password=True, width=300)
    login_button = ft.ElevatedButton("Login", on_click=go_to_form_page)

    login_page = ft.View(
        "/",
        [
            ft.AppBar(title=ft.Text("Login Page")),
            ft.Column(
                [
                    email_field,
                    password_field,
                    login_button,
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        ],
    )

    # ----------- PAGE 2: FORM -----------
    name_field = ft.TextField(label="Full Name", width=300)
    dob_picker = ft.TextField(label="Date of Birth (YYYY-MM-DD)", width=300)
    gender_dropdown = ft.Dropdown(
        label="Gender",
        width=300,
        options=[
            ft.dropdown.Option("Male"),
            ft.dropdown.Option("Female"),
            ft.dropdown.Option("Other"),
        ],
    )
    address_field = ft.TextField(label="Address", width=300)
    country_dropdown = ft.Dropdown(
        label="Country",
        width=300,
        options=[
            ft.dropdown.Option("Finland"),
            ft.dropdown.Option("Bangladesh"),
            ft.dropdown.Option("Italy"),
            ft.dropdown.Option("Switzerland"),
        ],
    )

    submit_button = ft.ElevatedButton("Show Details", on_click=go_to_details_page)
    back_button = ft.TextButton("← Back to Login", on_click=go_to_login_page)

    form_page = ft.View(
        "/form",
        [
            ft.AppBar(title=ft.Text("Form Page")),
            ft.Column(
                [
                    name_field,
                    dob_picker,
                    gender_dropdown,
                    address_field,
                    country_dropdown,
                    submit_button,
                    back_button,
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        ],
    )

    # ----------- PAGE 3: SHOW DETAILS -----------
    info_card = ft.Card(
        content=ft.Container(
            content=ft.Column([]),
            padding=20,
        ),
    )

    back_home_button = ft.TextButton("← Back to Form", on_click=lambda e: page.go("/form"))

    details_page = ft.View(
        "/details",
        [
            ft.AppBar(title=ft.Text("Show Details Page")),
            info_card,
            back_home_button,
        ],
    )

    # ----------- ROUTER -----------
    def route_change(route):
        page.views.clear()
        if page.route == "/":
            page.views.append(login_page)
        elif page.route == "/form":
            page.views.append(form_page)
        elif page.route == "/details":
            page.views.append(details_page)
        page.update()

    page.on_route_change = route_change
    page.go("/")


ft.app(target=main)