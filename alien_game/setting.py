class setting:
    def __init__(self):
        #ship setting
        self.width = 1200.0
        self.height = 800.0
        self.bg_color = (230, 230, 230)
        self.ship_speed = 4.0
        self.ship_limit = 1
        #bullet setting
        self.bullet_width = 3.0
        self.bullet_height = 15.0
        self.bullet_color = (30, 30, 30)
        self.bullet_speed = 6.0
        self.bullet_allowed = 5.0
        #alien setting
        self.alien_speed = 1.0
        self.fleet_drop_speed = 200.0
        self.alien_point = 50
        # fleet_direction of 1 represents right; -1 represents left.
        self.fleet_direction = 1
