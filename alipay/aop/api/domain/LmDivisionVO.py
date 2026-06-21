#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LmDivisionVO(AlipayModel):
    division_code: Optional[str] = None
    division_level: Optional[str] = None
    division_name: Optional[str] = None
    parent_id: Optional[str] = None
    pinyin: Optional[str] = None
