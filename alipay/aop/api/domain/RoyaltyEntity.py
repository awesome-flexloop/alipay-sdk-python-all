#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RoyaltyEntity(AlipayModel):
    account: Optional[str] = None
    account_open_id: Optional[str] = None
    bind_login_name: Optional[str] = None
    login_name: Optional[str] = None
    memo: Optional[str] = None
    name: Optional[str] = None
    type: Optional[str] = None
