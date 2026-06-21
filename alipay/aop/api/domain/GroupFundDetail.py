#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupFundDetail(AlipayModel):
    amount: Optional[str] = None
    receiver_user_id: Optional[str] = None
    sender_user_id: Optional[str] = None
    status: Optional[str] = None
