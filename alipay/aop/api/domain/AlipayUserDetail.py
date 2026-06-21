#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDetail(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    certified: Optional[str] = None
    logon_id: Optional[str] = None
    real_name: Optional[str] = None
    sex: Optional[str] = None
    user_status: Optional[str] = None
    user_type: Optional[str] = None
