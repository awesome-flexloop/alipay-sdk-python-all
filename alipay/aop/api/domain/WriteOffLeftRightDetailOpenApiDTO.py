#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MultiCurrencyMoneyOpenApi import MultiCurrencyMoneyOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WriteOffLeftRightDetailOpenApiDTO(AlipayModel):
    inst_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    left_apply_write_off_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    left_bill_no: Optional[str] = None
    left_write_off_bill_type: Optional[str] = None
    right_apply_write_off_amt: Optional[MultiCurrencyMoneyOpenApi] = None
    right_bill_no: Optional[str] = None
    right_write_off_bill_type: Optional[str] = None
