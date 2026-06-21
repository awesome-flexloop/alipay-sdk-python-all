#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishRuleInfo import KbdishRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishRuleDeleteModel(AlipayModel):
    kb_dish_rule_info: Optional[KbdishRuleInfo] = None
