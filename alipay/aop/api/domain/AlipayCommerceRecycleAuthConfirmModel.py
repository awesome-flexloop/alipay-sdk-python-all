#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRecycleAuthConfirmModel(AlipayModel):
    login_id: Optional[str] = None
    scene: Optional[str] = None
    verify_code: Optional[str] = None
