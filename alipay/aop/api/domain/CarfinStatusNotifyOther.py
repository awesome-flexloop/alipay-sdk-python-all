#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinStatusNotifyOther(AlipayModel):
    approve_not_submit_code: Optional[str] = None
    approve_not_submit_msg: Optional[str] = None
    pay_method: Optional[str] = None
