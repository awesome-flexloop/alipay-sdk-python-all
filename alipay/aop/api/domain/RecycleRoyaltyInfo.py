#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleRoyaltyInfo(AlipayModel):
    amount: Optional[str] = None
    desc: Optional[str] = None
    role_type: Optional[str] = None
    trans_in: Optional[str] = None
    trans_in_login_id: Optional[str] = None
    trans_in_open_id: Optional[str] = None
    trans_in_type: Optional[str] = None
    trans_stage: Optional[str] = None
