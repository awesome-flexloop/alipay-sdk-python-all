#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TagInfo(AlipayModel):
    pre_identity: Optional[str] = None
    tag_key: Optional[str] = None
    tag_value: Optional[str] = None
