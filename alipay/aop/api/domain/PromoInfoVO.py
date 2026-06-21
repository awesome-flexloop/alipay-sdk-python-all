#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GovernmentPromoDetailInfoVO import GovernmentPromoDetailInfoVO
from alipay.aop.api.domain.MerchantPromoDetailInfoVO import MerchantPromoDetailInfoVO
from alipay.aop.api.domain.PlatformPromoDetailInfoVO import PlatformPromoDetailInfoVO
from alipay.aop.api.domain.StagePromoDetailInfoVO import StagePromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoInfoVO(AlipayModel):
    government_promo_detail: Optional[GovernmentPromoDetailInfoVO] = None
    government_total_amount: Optional[str] = None
    merchant_promo_detail: Optional[MerchantPromoDetailInfoVO] = None
    merchant_total_amount: Optional[str] = None
    order_amount: Optional[str] = None
    order_promo_sale_amount: Optional[str] = None
    platform_promo_detail: Optional[PlatformPromoDetailInfoVO] = None
    platform_total_amount: Optional[str] = None
    stage_promo_detail_list: Optional[List[StagePromoDetailInfoVO]] = None
    total_amount: Optional[str] = None
