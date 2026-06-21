#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserBillDetail(AlipayModel):
    alipay_login_id: Optional[str] = None
    alipay_uid: Optional[str] = None
    amount_before_tax: Optional[str] = None
    id_cert_no: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    real_name: Optional[str] = None
    user_bill_no: Optional[str] = None
