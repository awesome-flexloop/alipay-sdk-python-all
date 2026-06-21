#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EtravelHotelSupplyPriceDTO import EtravelHotelSupplyPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtravelHotelSupplyDayPrice(AlipayModel):
    date: Optional[str] = None
    price: Optional[EtravelHotelSupplyPriceDTO] = None
