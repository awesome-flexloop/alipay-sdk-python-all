#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CodeExtBean(AlipayModel):
    ch_info: Optional[str] = None
    code_token: Optional[str] = None
    code_type: Optional[str] = None
    table_name: Optional[str] = None
