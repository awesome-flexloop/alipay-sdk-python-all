#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BenefitGoodDetail import BenefitGoodDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalBenefitgoodsSyncModel(AlipayModel):
    operate_type: Optional[str] = None
    product: Optional[BenefitGoodDetail] = None
