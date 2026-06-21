#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FundRuleModelDTO import FundRuleModelDTO
from alipay.aop.api.domain.QuotaLimitModelDTO import QuotaLimitModelDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QuotaRuleModelDTO(AlipayModel):
    available_amount: Optional[str] = None
    excepted_amount: Optional[str] = None
    fund_rule_list: Optional[List[FundRuleModelDTO]] = None
    quota_limit_list: Optional[List[QuotaLimitModelDTO]] = None
    validity_period: Optional[str] = None
