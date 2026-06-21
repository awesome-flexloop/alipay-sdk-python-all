#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfOrderMemoInfo(AlipayModel):
    bd_name: Optional[str] = None
    other_memo: Optional[str] = None
