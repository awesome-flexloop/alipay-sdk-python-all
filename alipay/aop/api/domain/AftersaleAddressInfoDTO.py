#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AftersaleAddressInfoDTO(AlipayModel):
    area: Optional[str] = None
    city: Optional[str] = None
    detail: Optional[str] = None
    phone_number: Optional[str] = None
    province: Optional[str] = None
    user_name: Optional[str] = None
