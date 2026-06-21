#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TuitionISVChargeDetailDTO import TuitionISVChargeDetailDTO
from alipay.aop.api.domain.TuitionMoneyDTO import TuitionMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TuitionISVAmountInfoDTO(AlipayModel):
    charge_details: Optional[List[TuitionISVChargeDetailDTO]] = None
    exchange_rate: Optional[str] = None
    original_amount: Optional[TuitionMoneyDTO] = None
    target_amount: Optional[TuitionMoneyDTO] = None
    total_amount: Optional[TuitionMoneyDTO] = None
