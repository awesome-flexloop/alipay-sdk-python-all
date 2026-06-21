#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodExpirationListDTO(AlipayModel):
    good_effective_duration: Optional[str] = None
    good_expiration_time: Optional[str] = None
    good_prd_time: Optional[str] = None
