#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Userbase(AlipayModel):
    birthday: Optional[str] = None
    gender: Optional[str] = None
    height: Optional[str] = None
    insurance_type: Optional[str] = None
    live_area_name: Optional[str] = None
    name: Optional[str] = None
    weight: Optional[str] = None
