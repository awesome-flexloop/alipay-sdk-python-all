#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MemberCardPayEffectiveItemRule import MemberCardPayEffectiveItemRule
from alipay.aop.api.domain.MemberCardPayEffectiveShopRule import MemberCardPayEffectiveShopRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MemberCardPayEffectiveRule(AlipayModel):
    item_rule: Optional[MemberCardPayEffectiveItemRule] = None
    shop_rules: Optional[List[MemberCardPayEffectiveShopRule]] = None
    smids: Optional[str] = None
