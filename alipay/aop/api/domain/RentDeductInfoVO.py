#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentDeductInfoVO(AlipayModel):
    sign_scene: Optional[str] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
