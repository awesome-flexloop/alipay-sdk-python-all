#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerZmcardIdentityQueryModel(AlipayModel):
    guest_open_id: Optional[str] = None
    guest_uid: Optional[str] = None
    host_open_id: Optional[str] = None
    host_uid: Optional[str] = None
    role_type: Optional[str] = None
    source: Optional[str] = None
