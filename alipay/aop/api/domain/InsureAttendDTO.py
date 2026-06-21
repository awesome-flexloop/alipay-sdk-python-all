#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsureAttendDTO(AlipayModel):
    attend_time: Optional[str] = None
    attend_type: Optional[str] = None
    back_url: Optional[str] = None
    coordinates: Optional[str] = None
    distance: Optional[str] = None
