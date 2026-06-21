#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RuleDefine import RuleDefine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WalletUseRule(AlipayModel):
    merchant_rule: Optional[str] = None
    rule_define: Optional[RuleDefine] = None
