#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployeeInviteQueryModel(AlipayModel):
    create_share_code: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    page_content_code: Optional[str] = None
    withholding_sign_str: Optional[str] = None
