#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.Amount import Amount
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GiftInfoDTO(AlipayModel):
    floor_amount: Optional[Amount] = None
    gift: Optional[str] = None
