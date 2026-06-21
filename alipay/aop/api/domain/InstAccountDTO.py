#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstAccountDTO(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
    bank_code: Optional[str] = None
    biz_param: Optional[str] = None
    currency: Optional[str] = None
    org_unit: Optional[str] = None
    user_id: Optional[str] = None
