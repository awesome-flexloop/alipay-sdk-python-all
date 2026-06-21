#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CrowdConstraintInfo import CrowdConstraintInfo
from alipay.aop.api.domain.InteligentBudgetInfo import InteligentBudgetInfo
from alipay.aop.api.domain.InteligentConstraintInfo import InteligentConstraintInfo
from alipay.aop.api.domain.InteligentPromoTool import InteligentPromoTool
from alipay.aop.api.domain.InteligentPublishChannel import InteligentPublishChannel
from alipay.aop.api.domain.IntelligentPromoEffect import IntelligentPromoEffect
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentGeneralMerchantPromo(AlipayModel):
    camp_id: Optional[str] = None
    crowd_constraint: Optional[CrowdConstraintInfo] = None
    desc: Optional[str] = None
    ext_info: Optional[str] = None
    forecast_effect: Optional[IntelligentPromoEffect] = None
    inteligent_budget: Optional[InteligentBudgetInfo] = None
    inteligent_constraint: Optional[InteligentConstraintInfo] = None
    inteligent_promo_tools: Optional[List[InteligentPromoTool]] = None
    inteligent_publish_channels: Optional[List[InteligentPublishChannel]] = None
    merchant_promo_type: Optional[str] = None
    name: Optional[str] = None
    template_id: Optional[str] = None
