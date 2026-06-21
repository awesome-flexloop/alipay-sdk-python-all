#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessItem(AlipayModel):
    business_appid: Optional[str] = None
    business_payee_id: Optional[str] = None
    business_pid: Optional[str] = None
    business_type: Optional[str] = None
