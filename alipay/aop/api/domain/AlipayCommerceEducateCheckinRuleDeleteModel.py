#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCheckinRuleDeleteModel(AlipayModel):
    inst_id: Optional[str] = None
    rule_id: Optional[str] = None
