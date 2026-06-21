#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MallPayGroupApplyRule(AlipayModel):
    biz_rule_id: Optional[str] = None
    biz_rule_name: Optional[str] = None
    biz_rule_type: Optional[str] = None
    status: Optional[str] = None
