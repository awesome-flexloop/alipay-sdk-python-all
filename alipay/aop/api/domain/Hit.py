#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Hit(AlipayModel):
    action_param: Optional[str] = None
    action_type: Optional[str] = None
    biz_id: Optional[str] = None
    desc: Optional[str] = None
    ext_info: Optional[str] = None
    icon: Optional[str] = None
    name: Optional[str] = None
    provider: Optional[str] = None
