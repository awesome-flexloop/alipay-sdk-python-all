#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InfraTemplateEnumRuleResp import InfraTemplateEnumRuleResp
from alipay.aop.api.domain.InfraTemplateMoneyRuleResp import InfraTemplateMoneyRuleResp
from alipay.aop.api.domain.InfraTemplateRuleResp import InfraTemplateRuleResp
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreativeTemplateDetailRes(AlipayModel):
    desc: Optional[str] = None
    enum_rules: Optional[List[InfraTemplateEnumRuleResp]] = None
    key: Optional[str] = None
    max_num: Optional[str] = None
    money_rules: Optional[List[InfraTemplateMoneyRuleResp]] = None
    need: Optional[str] = None
    rules: Optional[List[InfraTemplateRuleResp]] = None
    show_name: Optional[str] = None
    type: Optional[str] = None
