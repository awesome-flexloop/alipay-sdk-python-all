#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaaSInvoker(AlipayModel):
    aliyun_user_id: Optional[str] = None
    invoker_type: Optional[str] = None
    tenant: Optional[str] = None
    tenant_id: Optional[str] = None
    user: Optional[str] = None
    user_type: Optional[str] = None
