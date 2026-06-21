#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsInsmopRetainQueryModel(AlipayModel):
    access_token: Optional[str] = None
    ins_code: Optional[str] = None
