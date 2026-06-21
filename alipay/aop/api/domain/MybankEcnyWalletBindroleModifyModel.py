#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankEcnyWalletBindroleModifyModel(AlipayModel):
    bind_scene: Optional[str] = None
    out_request_no: Optional[str] = None
    role_type: Optional[str] = None
    wallet_id: Optional[str] = None
