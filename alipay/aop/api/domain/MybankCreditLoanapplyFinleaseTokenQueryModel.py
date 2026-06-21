#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyFinleaseTokenQueryModel(AlipayModel):
    alipay_id: Optional[str] = None
    biz_context: Optional[str] = None
    biz_sence: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    open_id: Optional[str] = None
    option_type: Optional[str] = None
    request_date: Optional[str] = None
    request_id: Optional[str] = None
