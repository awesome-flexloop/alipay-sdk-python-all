#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RuleLimitShopContentDTO import RuleLimitShopContentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RuleLimitContentExtDTO(AlipayModel):
    limit_type: Optional[str] = None
    limit_value: Optional[str] = None
    rule_limit_shop_content: Optional[RuleLimitShopContentDTO] = None
