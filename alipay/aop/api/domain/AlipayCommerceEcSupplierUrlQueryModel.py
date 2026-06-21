#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcSupplierUrlQueryModel(AlipayModel):
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_rule_id: Optional[str] = None
    need_sign_url: Optional[str] = None
    service_id: Optional[str] = None
