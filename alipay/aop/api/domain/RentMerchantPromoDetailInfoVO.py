#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentMerchantPromoDetailInfoVO(AlipayModel):
    sesame_promo_amount: Optional[str] = None
    voucher_promo_amount: Optional[str] = None
