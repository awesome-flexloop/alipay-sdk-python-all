#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EmployeeTitleInfoDTO(AlipayModel):
    address: Optional[str] = None
    name: Optional[str] = None
    open_bank_account: Optional[str] = None
    open_bank_name: Optional[str] = None
    tax_register_no: Optional[str] = None
    telephone: Optional[str] = None
    title_id: Optional[str] = None
    title_tag: Optional[str] = None
