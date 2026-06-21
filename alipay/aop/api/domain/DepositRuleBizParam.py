#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DepositRuleBizParam(AlipayModel):
    need_send_inner_msg: Optional[str] = None
