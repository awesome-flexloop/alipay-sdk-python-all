#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PromoContentBizVO import PromoContentBizVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServicePromoBaseVO(AlipayModel):
    biz_status: Optional[str] = None
    promo_booth_id: Optional[str] = None
    promo_contents: Optional[List[PromoContentBizVO]] = None
    promo_entity_codes: Optional[str] = None
    promo_entity_type: Optional[str] = None
    promo_record_id: Optional[str] = None
    reject_reason: Optional[str] = None
