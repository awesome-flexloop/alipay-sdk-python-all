#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubPromoInfoVO import SubPromoInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoApplyItemDetailInfoVO(AlipayModel):
    apply_amount: Optional[str] = None
    budget_type: Optional[str] = None
    member_level: Optional[str] = None
    promotion_sub_type: Optional[str] = None
    promotion_type: Optional[str] = None
    sub_promo_infos: Optional[List[SubPromoInfoVO]] = None
