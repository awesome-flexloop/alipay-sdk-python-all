#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBenefitSingleQueryModel(AlipayModel):
    out_benefit_id: Optional[str] = None
    template_id: Optional[str] = None
