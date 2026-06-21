#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FreightFlowAllowedAccount(AlipayModel):
    allowed_account_name: Optional[str] = None
    allowed_account_no: Optional[str] = None
    allowed_account_type: Optional[str] = None
    expire_date: Optional[str] = None
