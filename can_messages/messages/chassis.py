from abstract.signals import Float, Enum
from abstract.modules import Module
from abstract.message import Message

chassis_control_mode = [
    (0, 'idle'),
    (1, 'change_position'),
    (2, 'zero_position'),
    (3, 'error')
]

chassis_status = [
    (0, 'ok'),
    (1, 'failed')
]

led_modes = [
    (0, 'off'),
    (1, 'on'),
    (2, 'blink')
]

db = [  
  Message(0x100, 'chassis_status', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('current_position', 0, 'degrees'),
    Enum('status', 32, 8, list=chassis_status),
    Enum('led_mode', 40, 8, list=led_modes),
  ]),

  Message(0x101, 'chassis_control_mode', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('target_position', 0, 'degrees'),
    Enum('control_mode', 32, 8, list=chassis_control_mode),
    Enum('led_mode', 40, 8, list=led_modes),
  ]),  


  Message(0x111, 'set_PI_position', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('p', 0, 'val'),
    Float('i', 32, 'val'),
  ]),

  Message(0x112, 'set_DF_position', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('d', 0, 'val'),
    Float('f', 32, 'val'),
  ]),

  Message(0x113, 'set_limits_position', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('maxIOutput', 0, 'val'),
    Float('maxOutput', 32, 'val'),
  ]),

  Message(0x114, 'set_PI_velocity', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('p', 0, 'val'),
    Float('i', 32, 'val'),
  ]),

  Message(0x115, 'set_DF_velocity', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('d', 0, 'val'),
    Float('f', 32, 'val'),
  ]),

  Message(0x116, 'set_limits_velocity', senders=[Module.JETSON], receivers=[Module.SENSOR], signals=[ 
    Float('maxIOutput', 0, 'val'),
    Float('maxOutput', 32, 'val'),
  ]),


  Message(0x117, 'get_PI_position', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('p', 0, 'val'),
    Float('i', 32, 'val'),
  ]),

  Message(0x118, 'get_DF_position', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('d', 0, 'val'),
    Float('f', 32, 'val'),
  ]),

  Message(0x119, 'get_limits_position', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('maxIOutput', 0, 'val'),
    Float('maxOutput', 32, 'val'),
  ]),

  Message(0x120, 'get_PI_velocity', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('p', 0, 'val'),
    Float('i', 32, 'val'),
  ]),

  Message(0x121, 'get_DF_velocity', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('d', 0, 'val'),
    Float('f', 32, 'val'),
  ]),

  Message(0x122, 'get_limits_velocity', senders=[Module.SENSOR], receivers=[Module.JETSON], signals=[ 
    Float('maxIOutput', 0, 'val'),
    Float('maxOutput', 32, 'val'),
  ]),
]