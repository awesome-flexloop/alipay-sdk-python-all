#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVChargeDetailDTO(AlipayModel):
    fee_amount: Optional[TuitionMoneyDTO] = None
    fee_name: Optional[str] = None
