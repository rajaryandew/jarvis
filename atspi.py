import gi

gi.require_version("Atspi", "2.0")
from gi.repository import Atspi

desktop = Atspi.get_desktop(0)


def get_elements(element: Atspi.Accessible):
    for i in range(element.get_child_count()):
        child = element.get_child_at_index(i)
        actions = child.get_n_actions()
        for i in range(actions):
            print(child.get_action_name(i))

        print(child.get_name())
        get_elements(child)


for i in range(desktop.get_child_count()):
    app = desktop.get_child_at_index(i)
    if app.get_name() == "Zen":
        get_elements(app)
