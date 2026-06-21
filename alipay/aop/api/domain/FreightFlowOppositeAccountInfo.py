#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowOppositeAccountInfo(AlipayModel):
    account_cert_no: Optional[str] = None
    account_cert_type: Optional[str] = None
    account_customer_type: Optional[str] = None
    account_inst_code: Optional[str] = None
    account_no: Optional[str] = None
    account_type: Optional[str] = None
