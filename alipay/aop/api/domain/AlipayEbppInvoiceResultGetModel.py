#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceResultGetModel(AlipayModel):
    apply_id: Optional[str] = None
    order_id: Optional[str] = None
    payee_register_no: Optional[str] = None
    platform_code: Optional[str] = None
    platform_user_id: Optional[str] = None
