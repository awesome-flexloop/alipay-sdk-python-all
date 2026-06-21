#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoApplyItemDetailInfoVO import PromoApplyItemDetailInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromoApplyItemInfoVO(AlipayModel):
    item_id: Optional[str] = None
    promo_apply_item_detail_infos: Optional[List[PromoApplyItemDetailInfoVO]] = None
    sku_id: Optional[str] = None
