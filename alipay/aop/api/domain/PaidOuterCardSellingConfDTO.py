#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaidOuterCardPriceDetailDTO import PaidOuterCardPriceDetailDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaidOuterCardSellingConfDTO(AlipayModel):
    end_date: Optional[str] = None
    price_detail: Optional[List[PaidOuterCardPriceDetailDTO]] = None
    selling_url: Optional[str] = None
    start_date: Optional[str] = None
