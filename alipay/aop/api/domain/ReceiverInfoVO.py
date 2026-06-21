#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ReceiverInfoVO(AlipayModel):
    area: Optional[str] = None
    city: Optional[str] = None
    detail_address: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    province: Optional[str] = None
