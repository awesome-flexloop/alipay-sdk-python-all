#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteligentMerchantPromo import InteligentMerchantPromo
from alipay.aop.api.domain.IntelligentPromoDetail import IntelligentPromoDetail
from alipay.aop.api.domain.IntelligentPromoEffect import IntelligentPromoEffect
from alipay.aop.api.domain.PromoOperatorInfo import PromoOperatorInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntelligentPromo(AlipayModel):
    allow_auto_delay: Optional[str] = None
    audit_status: Optional[str] = None
    create_request_no: Optional[str] = None
    creator_info: Optional[PromoOperatorInfo] = None
    desc: Optional[str] = None
    ext_info: Optional[str] = None
    forecast_effect: Optional[IntelligentPromoEffect] = None
    gmt_closed: Optional[str] = None
    gmt_enabled: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    merchant_promos: Optional[List[InteligentMerchantPromo]] = None
    name: Optional[str] = None
    owner_info: Optional[PromoOperatorInfo] = None
    parent_promo_id: Optional[str] = None
    plan_id: Optional[str] = None
    promo_id: Optional[str] = None
    promos: Optional[List[IntelligentPromoDetail]] = None
    status: Optional[str] = None
    sub_promo_ids: Optional[str] = None
    sub_status: Optional[str] = None
    template_id: Optional[str] = None
    type: Optional[str] = None
