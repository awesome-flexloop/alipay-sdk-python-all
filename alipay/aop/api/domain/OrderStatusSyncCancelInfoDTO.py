#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtravelHotelSupplyPriceDTO import EtravelHotelSupplyPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderStatusSyncCancelInfoDTO(AlipayModel):
    cancel_code: Optional[str] = None
    cancel_reason: Optional[str] = None
    penalty_amount: Optional[EtravelHotelSupplyPriceDTO] = None
