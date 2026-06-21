#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubAccountApplyRequest(AlipayModel):
    ou_code: Optional[str] = None
    source_uid: Optional[str] = None
