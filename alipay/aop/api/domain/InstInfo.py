#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstInfo(AlipayModel):
    inst_id: Optional[str] = None
    isv_inst_no: Optional[str] = None
