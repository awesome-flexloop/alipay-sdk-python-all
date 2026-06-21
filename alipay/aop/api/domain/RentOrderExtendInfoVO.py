#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderExtendInfoVO(AlipayModel):
    promised_send_time: Optional[str] = None
    rent_dispatch_id: Optional[str] = None
    scene_id: Optional[str] = None
    union_rent_tag: Optional[str] = None
