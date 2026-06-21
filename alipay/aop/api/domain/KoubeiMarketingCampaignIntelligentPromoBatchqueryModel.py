#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromoOperatorInfo import PromoOperatorInfo
from alipay.aop.api.domain.PromoPageInfo import PromoPageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingCampaignIntelligentPromoBatchqueryModel(AlipayModel):
    operator_context: Optional[PromoOperatorInfo] = None
    out_request_no: Optional[str] = None
    owner_info: Optional[PromoOperatorInfo] = None
    page_info: Optional[PromoPageInfo] = None
