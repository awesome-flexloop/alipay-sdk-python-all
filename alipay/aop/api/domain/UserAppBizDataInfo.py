#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserAppBizDataInfo(AlipayModel):
    category: Optional[str] = None
    desc: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    url: Optional[str] = None
    user_id: Optional[str] = None
