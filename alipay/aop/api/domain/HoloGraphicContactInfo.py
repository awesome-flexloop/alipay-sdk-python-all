#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HoloGraphicContactInfo(AlipayModel):
    call_frequency: Optional[str] = None
    call_time: Optional[str] = None
    called_frequency: Optional[str] = None
    called_time: Optional[str] = None
    mobile: Optional[str] = None
    talk_frequency: Optional[str] = None
    talk_time: Optional[str] = None
