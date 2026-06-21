#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentOrderSettleTargetDTO import RentOrderSettleTargetDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentOrderSettleInfoDTO(AlipayModel):
    out_trade_no: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_target: Optional[RentOrderSettleTargetDTO] = None
    trade_no: Optional[str] = None
