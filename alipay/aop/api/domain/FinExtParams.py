#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FinExtParams(AlipayModel):
    inst_appid: Optional[str] = None
    isv_code: Optional[str] = None
    page_return_url: Optional[str] = None
    source: Optional[str] = None
    time_expire: Optional[str] = None
