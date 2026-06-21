#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppSdkTestQueryModel(AlipayModel):
    int_body: Optional[str] = None
    string_str: Optional[str] = None
