#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryEducertifyResultGetModel(AlipayModel):
    biz_id: Optional[str] = None
    certify_auth_code: Optional[str] = None
    certify_token: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
