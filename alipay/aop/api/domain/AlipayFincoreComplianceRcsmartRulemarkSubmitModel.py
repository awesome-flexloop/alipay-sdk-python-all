#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RuleMarkInfo import RuleMarkInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcsmartRulemarkSubmitModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    file_id: Optional[str] = None
    request_id: Optional[str] = None
    rule_mark_info_list: Optional[List[RuleMarkInfo]] = None
