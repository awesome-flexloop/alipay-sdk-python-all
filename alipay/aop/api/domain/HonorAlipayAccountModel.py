#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorAlipayAccountModel(AlipayModel):
    account: Optional[str] = None
    alipay_user_id: Optional[str] = None
    open_id: Optional[str] = None
    priority: Optional[str] = None
    real_name: Optional[str] = None
