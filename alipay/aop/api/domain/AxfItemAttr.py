#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfItemAttr(AlipayModel):
    attr_key: Optional[str] = None
    attr_name: Optional[str] = None
    attr_value: Optional[str] = None
    show_text: Optional[str] = None
