#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMemberBenefitQueryModel(AlipayModel):
    benefit_activity_id: Optional[str] = None
    open_id: Optional[str] = None
    out_product_id: Optional[str] = None
    product_type: Optional[str] = None
    source_channel: Optional[str] = None
    user_id: Optional[str] = None
