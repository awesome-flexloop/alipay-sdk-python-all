#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OperatorData(AlipayModel):
    avatar: Optional[str] = None
    operator_id: Optional[str] = None
    operator_name: Optional[str] = None
    operator_open_id: Optional[str] = None
