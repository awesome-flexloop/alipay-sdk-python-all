#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LabelUpdateDetail(AlipayModel):
    biz_timestamp: Optional[str] = None
    tag_code: Optional[str] = None
    tag_value: Optional[str] = None
