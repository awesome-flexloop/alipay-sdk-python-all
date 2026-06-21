#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentMerchantPromoDetailInfoVO import RentMerchantPromoDetailInfoVO
from alipay.aop.api.domain.RentPlatformPromoDetailInfoVO import RentPlatformPromoDetailInfoVO
from alipay.aop.api.domain.RentStagePromoDetailInfoVO import RentStagePromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPromoInfoVO(AlipayModel):
    merchant_promo_detail: Optional[RentMerchantPromoDetailInfoVO] = None
    merchant_total_amount: Optional[str] = None
    order_amount: Optional[str] = None
    order_promo_sale_amount: Optional[str] = None
    platform_promo_detail: Optional[RentPlatformPromoDetailInfoVO] = None
    platform_total_amount: Optional[str] = None
    stage_promo_detail_list: Optional[List[RentStagePromoDetailInfoVO]] = None
    total_amount: Optional[str] = None
