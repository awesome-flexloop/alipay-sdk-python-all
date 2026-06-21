#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MerchantPromoDetailInfoVO import MerchantPromoDetailInfoVO
from alipay.aop.api.domain.PlatformPromoDetailInfoVO import PlatformPromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentPlanPromoDetailInfoVO(AlipayModel):
    merchant_promo_amount: Optional[str] = None
    merchant_promo_detail: Optional[MerchantPromoDetailInfoVO] = None
    plan_pay_amount: Optional[str] = None
    plan_pay_no: Optional[str] = None
    platform_promo_amount: Optional[str] = None
    platform_promo_detail: Optional[PlatformPromoDetailInfoVO] = None
    promo_amount: Optional[str] = None
