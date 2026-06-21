#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MemberCardCreatePrepaidPromotionPlanInfo import MemberCardCreatePrepaidPromotionPlanInfo
from alipay.aop.api.domain.MemberCardOperator import MemberCardOperator
from alipay.aop.api.domain.MemberCardPayEffectiveRule import MemberCardPayEffectiveRule
from alipay.aop.api.domain.MemberCardTemplateConfig import MemberCardTemplateConfig
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardSetModifyRequest(AlipayModel):
    card_template_config: Optional[MemberCardTemplateConfig] = None
    member_product_id: Optional[str] = None
    operator: Optional[MemberCardOperator] = None
    pay_effective_rule: Optional[MemberCardPayEffectiveRule] = None
    prepaid_promotion_plans: Optional[MemberCardCreatePrepaidPromotionPlanInfo] = None
