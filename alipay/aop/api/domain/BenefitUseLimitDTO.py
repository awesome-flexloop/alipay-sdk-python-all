#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CashBackInfoDTO import CashBackInfoDTO
from alipay.aop.api.domain.DiscountInfoDTO import DiscountInfoDTO
from alipay.aop.api.domain.GiftInfoDTO import GiftInfoDTO
from alipay.aop.api.domain.ReduceByInfoDTO import ReduceByInfoDTO
from alipay.aop.api.domain.ReduceToInfoDTO import ReduceToInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitUseLimitDTO(AlipayModel):
    benefit_content_type: Optional[str] = None
    cash_back_info: Optional[CashBackInfoDTO] = None
    description: Optional[str] = None
    discount_info: Optional[DiscountInfoDTO] = None
    gift_info: Optional[GiftInfoDTO] = None
    reduce_by_info: Optional[ReduceByInfoDTO] = None
    reducy_to_info: Optional[ReduceToInfoDTO] = None
