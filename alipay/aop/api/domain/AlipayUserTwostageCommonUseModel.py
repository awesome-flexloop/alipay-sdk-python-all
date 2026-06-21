#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserTwostageCommonUseModel(AlipayModel):
    dynamic_id: Optional[str] = None
    pay_check_strategy: Optional[str] = None
    pay_pid: Optional[str] = None
    sence_no: Optional[str] = None
