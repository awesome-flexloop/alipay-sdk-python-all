#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoApplyItemInfoVO import PromoApplyItemInfoVO
from alipay.aop.api.domain.PromoApplySummaryInfoVO import PromoApplySummaryInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoApplyInfoVO(AlipayModel):
    promo_apply_item_infos: Optional[List[PromoApplyItemInfoVO]] = None
    promo_apply_summary_infos: Optional[List[PromoApplySummaryInfoVO]] = None
