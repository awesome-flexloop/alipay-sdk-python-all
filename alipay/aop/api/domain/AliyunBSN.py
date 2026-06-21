#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AliyunBSN(AlipayModel):
    assign_ts: Optional[str] = None
    beian_num: Optional[str] = None
    bsn: Optional[str] = None
    status: Optional[str] = None
