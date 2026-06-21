#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExpenseControlInfo import ExpenseControlInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcSupplierHomepageurlQueryModel(AlipayModel):
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_control_info: Optional[ExpenseControlInfo] = None
    service_id: Optional[str] = None
