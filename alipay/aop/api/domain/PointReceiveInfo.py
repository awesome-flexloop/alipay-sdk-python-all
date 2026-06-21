#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PointReceiveInfo(AlipayModel):
    msg: Optional[str] = None
    received_point_amount: Optional[str] = None
    result: Optional[str] = None
