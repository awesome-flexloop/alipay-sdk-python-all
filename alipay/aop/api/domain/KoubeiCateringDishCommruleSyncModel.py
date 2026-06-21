#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbdishCommRuleInfo import KbdishCommRuleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCommruleSyncModel(AlipayModel):
    kbdish_comm_rule_info_list: Optional[List[KbdishCommRuleInfo]] = None
