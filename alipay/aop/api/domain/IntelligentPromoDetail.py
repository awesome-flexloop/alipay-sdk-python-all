#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BudgetInfo import BudgetInfo
from alipay.aop.api.domain.ConstraintInfo import ConstraintInfo
from alipay.aop.api.domain.CrowdConstraintInfo import CrowdConstraintInfo
from alipay.aop.api.domain.IntelligentPromoEffect import IntelligentPromoEffect
from alipay.aop.api.domain.PromoTool import PromoTool
from alipay.aop.api.domain.PublishChannel import PublishChannel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IntelligentPromoDetail(AlipayModel):
    budget: Optional[BudgetInfo] = None
    camp_id: Optional[str] = None
    constraint: Optional[ConstraintInfo] = None
    crowd_constraint: Optional[CrowdConstraintInfo] = None
    desc: Optional[str] = None
    ext_info: Optional[str] = None
    forecast_effect: Optional[IntelligentPromoEffect] = None
    merchant_promo_type: Optional[str] = None
    name: Optional[str] = None
    promo_tools: Optional[List[PromoTool]] = None
    publish_channels: Optional[List[PublishChannel]] = None
    template_id: Optional[str] = None
