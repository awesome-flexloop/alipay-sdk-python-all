#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityLimitationDTO import ActivityLimitationDTO
from alipay.aop.api.domain.FullDiscountDTO import FullDiscountDTO
from alipay.aop.api.domain.FullGiftDTO import FullGiftDTO
from alipay.aop.api.domain.FullReductionDTO import FullReductionDTO
from alipay.aop.api.domain.RechargeDTO import RechargeDTO
from alipay.aop.api.domain.SpecialPriceDTO import SpecialPriceDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KmsBakingPromotionDTO(AlipayModel):
    activity_limitation: Optional[ActivityLimitationDTO] = None
    available_date: Optional[str] = None
    available_end_time: Optional[str] = None
    available_start_time: Optional[str] = None
    data_id: Optional[str] = None
    description: Optional[str] = None
    end_time: Optional[str] = None
    exclusive: Optional[str] = None
    full_discount: Optional[FullDiscountDTO] = None
    full_gift: Optional[FullGiftDTO] = None
    full_reduction: Optional[FullReductionDTO] = None
    member_promotion: Optional[str] = None
    operation_name: Optional[str] = None
    operation_time: Optional[str] = None
    promotion_channel: Optional[str] = None
    promotion_id: Optional[str] = None
    promotion_name: Optional[str] = None
    promotion_scope: Optional[str] = None
    promotion_type: Optional[str] = None
    recharge: Optional[RechargeDTO] = None
    special_price: Optional[SpecialPriceDTO] = None
    start_time: Optional[str] = None
