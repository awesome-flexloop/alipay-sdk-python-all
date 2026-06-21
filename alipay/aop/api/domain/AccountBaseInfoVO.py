#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccountBaseInfoVO(AlipayModel):
    act_no: Optional[str] = None
    act_status: Optional[str] = None
    act_type: Optional[str] = None
