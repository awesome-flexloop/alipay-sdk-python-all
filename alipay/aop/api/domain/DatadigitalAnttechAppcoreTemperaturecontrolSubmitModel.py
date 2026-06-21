#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechAppcoreTemperaturecontrolSubmitModel(AlipayModel):
    company_uscc: Optional[str] = None
    heating_mode: Optional[str] = None
    open_id: Optional[str] = None
    resident_id: Optional[str] = None
    room_temperature: Optional[str] = None
    set_temperature: Optional[str] = None
    set_time: Optional[str] = None
    user_id: Optional[str] = None
