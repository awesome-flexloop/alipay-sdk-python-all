#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalBenefitInfoQueryModel(AlipayModel):
    benefit_id: Optional[str] = None
    biz_id: Optional[str] = None
    open_id: Optional[str] = None
    out_benefit_id: Optional[str] = None
    user_id: Optional[str] = None
