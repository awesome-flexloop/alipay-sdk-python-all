#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AreaInfoVO import AreaInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegisteredAddressVO(AlipayModel):
    city: Optional[AreaInfoVO] = None
    custom: Optional[str] = None
    district: Optional[AreaInfoVO] = None
    province: Optional[AreaInfoVO] = None
