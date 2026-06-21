#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentMerchantPromoDetailInfoVO import RentMerchantPromoDetailInfoVO
from alipay.aop.api.domain.RentPlatformPromoDetailInfoVO import RentPlatformPromoDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentInstallmentPlanPromoDetailInfoVO(AlipayModel):
    merchant_promo_amount: Optional[str] = None
    merchant_promo_detail: Optional[RentMerchantPromoDetailInfoVO] = None
    plan_pay_amount: Optional[str] = None
    plan_pay_no: Optional[str] = None
    platform_promo_amount: Optional[str] = None
    platform_promo_detail: Optional[RentPlatformPromoDetailInfoVO] = None
    promo_amount: Optional[str] = None
