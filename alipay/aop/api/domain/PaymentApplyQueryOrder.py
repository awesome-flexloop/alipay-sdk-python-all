#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentApplyQueryOrder(AlipayModel):
    apply_relative_id_list: Optional[str] = None
    arrangement_no: Optional[str] = None
    bill_no: Optional[str] = None
    inv_accept_status: Optional[str] = None
    invoice_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    settle_status_list: Optional[str] = None
    type: Optional[str] = None
