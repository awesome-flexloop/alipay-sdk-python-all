#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectIsvInfo(AlipayModel):
    is_ts_binding: Optional[str] = None
    isv_name: Optional[str] = None
    isv_pid: Optional[str] = None
