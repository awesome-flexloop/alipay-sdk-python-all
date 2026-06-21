#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkloanAuthorderInitializeModel(AlipayModel):
    access_type: Optional[str] = None
    loan_type: Optional[str] = None
    merchant_biz_no: Optional[str] = None
    operator_cert_no: Optional[str] = None
