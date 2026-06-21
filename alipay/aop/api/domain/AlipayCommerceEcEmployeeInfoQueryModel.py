#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployeeInfoQueryModel(AlipayModel):
    alipay_logon_id: Optional[str] = None
    employee_cert_no: Optional[str] = None
    employee_cert_type: Optional[str] = None
    employee_email: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
