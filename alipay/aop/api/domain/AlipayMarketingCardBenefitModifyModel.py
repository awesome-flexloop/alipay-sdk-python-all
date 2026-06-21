#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.McardTemplateBenefit import McardTemplateBenefit
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCardBenefitModifyModel(AlipayModel):
    benefit_id: Optional[str] = None
    mcard_template_benefit: Optional[McardTemplateBenefit] = None
