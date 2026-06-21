#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppMessageSubscriptionModifyModel(AlipayModel):
    auth_token: Optional[str] = None
    auth_type: Optional[str] = None
    comm_type: Optional[str] = None
    tag: Optional[str] = None
    topic: Optional[str] = None
