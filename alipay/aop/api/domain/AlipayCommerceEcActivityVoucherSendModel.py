#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcActivityVoucherSendModel(AlipayModel):
    activity_id: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    out_biz_no: Optional[str] = None
