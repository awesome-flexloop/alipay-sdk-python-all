#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RentInstallmentInfoVO import RentInstallmentInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentPlanInfoVO(AlipayModel):
    installments: Optional[List[RentInstallmentInfoVO]] = None
    rent_end_time: Optional[str] = None
    rent_start_time: Optional[str] = None
