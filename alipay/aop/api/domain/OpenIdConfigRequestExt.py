#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenIdConfigRequestExt(AlipayModel):
    biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    cal_type: Optional[str] = None
    execute_mode: Optional[str] = None
    gray_mode: Optional[str] = None
    gray_ratio: Optional[str] = None
    gray_users: Optional[str] = None
