#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenContentIotCouponQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    auth_pid: Optional[str] = None
    ftoken: Optional[str] = None
