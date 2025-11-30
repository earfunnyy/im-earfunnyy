from fasthtml.common import *
from mangum import Mangum

from components import CommandLine, CopyableLink
from styles import terminal_css

app, rt = fast_app(hdrs=(Style(terminal_css),))


@rt("/")
def get():
    return Titled(
        "earfunnyy",
        H1(
            "System.init()",
            style="border-bottom: 2px solid #00ff41; padding-bottom: 10px;",
        ),
        CommandLine(
            "whoami", " Developer |  Business Intelligence |  Import Library Engineer"
        ),
        CommandLine(
            "cat stack.txt",
            Ul(
                Li("Database (MySQL, Snowflake, SQL Server)"),
                Li("Machine Learning"),
                Li("DevOps ((soon))"),
            ),
        ),
        CommandLine(
            "ls ./projects",
            Table(
                Tr(Th("Name"), Th("Status"), Th("Link")),
                Tr(
                    Td("Github"),
                    Td("Active"),
                    Td(A("earfunnyy", href="https://github.com/earfunnyy")),
                ),
                Tr(
                    Td("LinkedIn"),
                    Td("Active"),
                    Td(
                        A(
                            "Muhammad Daffa Irfani",
                            href="https://www.linkedin.com/in/muhammad-daffa-irfani/",
                        )
                    ),
                ),
                style="width: 100%; text-align: left;",
            ),
        ),
        CommandLine("echo $EMAIL", "irfani.muhammaddaffa@gmail.com"),
        Div(
            Span("visitor@portfolio:~$ ", cls="prompt"),
            Span("_", cls="cursor"),
            style="margin-top: 40px;",
        ),
    )


# serve()

handler = Mangum(app)
