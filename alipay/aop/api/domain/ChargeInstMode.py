#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ChargeInstMode(AlipayModel):
    charge_inst: Optional[str] = None
    charge_inst_name: Optional[str] = None
    city: Optional[str] = None
    province: Optional[str] = None
