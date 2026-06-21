#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IndrISVChargeDetailDTO import IndrISVChargeDetailDTO
from alipay.aop.api.domain.IndrMoneyDTO import IndrMoneyDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndrISVAmountInfoDTO(AlipayModel):
    charge_details: Optional[IndrISVChargeDetailDTO] = None
    exchange_rate: Optional[str] = None
    original_amount: Optional[IndrMoneyDTO] = None
    target_amount: Optional[IndrMoneyDTO] = None
    total_amount: Optional[IndrMoneyDTO] = None
