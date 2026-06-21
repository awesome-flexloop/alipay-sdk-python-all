#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantRole(AlipayModel):
    operator_num: Optional[str] = None
    permission_num: Optional[str] = None
    role_code: Optional[str] = None
    role_id: Optional[str] = None
    role_name: Optional[str] = None
