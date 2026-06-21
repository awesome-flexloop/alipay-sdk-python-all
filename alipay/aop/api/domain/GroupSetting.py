#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GroupSetting(AlipayModel):
    group_name: Optional[str] = None
    is_openinv: Optional[str] = None
    public_notice: Optional[str] = None
