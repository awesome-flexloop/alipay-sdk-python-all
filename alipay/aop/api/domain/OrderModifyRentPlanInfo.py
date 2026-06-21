#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderModifyRentInstallment import OrderModifyRentInstallment
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderModifyRentPlanInfo(AlipayModel):
    installments: Optional[List[OrderModifyRentInstallment]] = None
    rent_end_time: Optional[str] = None
    rent_start_time: Optional[str] = None
