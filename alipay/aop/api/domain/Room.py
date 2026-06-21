#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Passenger import Passenger
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Room(AlipayModel):
    guests: Optional[List[Passenger]] = None
    room_type: Optional[str] = None
