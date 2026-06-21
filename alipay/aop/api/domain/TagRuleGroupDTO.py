#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagRuleItemDTO import TagRuleItemDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagRuleGroupDTO(AlipayModel):
    rule_items: Optional[List[TagRuleItemDTO]] = None
