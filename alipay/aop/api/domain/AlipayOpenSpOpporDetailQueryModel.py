#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpOpporDetailQueryModel(AlipayModel):
    isv_pid: Optional[str] = None
    oppor_id: Optional[str] = None
