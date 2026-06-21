#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeTitleDTO(AlipayModel):
    account_id: Optional[str] = None
    create_by: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    modify_by: Optional[str] = None
    open_id: Optional[str] = None
    tax_register_no: Optional[str] = None
    title_id: Optional[str] = None
    title_tag: Optional[str] = None
    user_id: Optional[str] = None
