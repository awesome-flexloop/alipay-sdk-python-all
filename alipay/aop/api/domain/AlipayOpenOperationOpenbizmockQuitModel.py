#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenOperationOpenbizmockQuitModel(AlipayModel):
    open_id: Optional[str] = None
    userid: Optional[str] = None
    xixihha: Optional[str] = None
