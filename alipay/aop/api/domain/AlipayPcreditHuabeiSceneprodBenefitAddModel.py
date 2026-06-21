#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiSceneprodBenefitAddModel(AlipayModel):
    benefit_id: Optional[str] = None
    budget_amount: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    request_from: Optional[str] = None
    upper_benefit_id: Optional[str] = None
    upper_seller_id: Optional[str] = None
