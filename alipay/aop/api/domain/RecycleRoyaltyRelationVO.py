#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleRoyaltyRelationVO(AlipayModel):
    bind_role_id: Optional[str] = None
    bind_role_login_id: Optional[str] = None
    bind_role_open_id: Optional[str] = None
    bind_role_type: Optional[str] = None
    bind_wallet_id: Optional[str] = None
    bind_wallet_login_id: Optional[str] = None
    bind_wallet_open_id: Optional[str] = None
    bind_wallet_type: Optional[str] = None
