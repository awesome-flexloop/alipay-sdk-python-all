#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromoOperatorInfo import PromoOperatorInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignIntelligentShopConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    operator_context: Optional[PromoOperatorInfo] = None
    out_request_no: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    partner_id: Optional[str] = None
    plan_id: Optional[str] = None
    promo_id: Optional[str] = None
    template_code: Optional[str] = None
