#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryDetailAopResult(AlipayModel):
    batch_no: Optional[str] = None
    detail_no: Optional[str] = None
    ext_param: Optional[str] = None
    fail_message: Optional[str] = None
    last_modified: Optional[str] = None
    order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    payee_id: Optional[str] = None
    payer_id: Optional[str] = None
    service_charge: Optional[str] = None
    status: Optional[str] = None
