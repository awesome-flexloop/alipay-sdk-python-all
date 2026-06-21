#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PeriodRuleParams import PeriodRuleParams
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserAgreementTransferModel(AlipayModel):
    agreement_no: Optional[str] = None
    period_rule_params: Optional[PeriodRuleParams] = None
    target_product_code: Optional[str] = None
