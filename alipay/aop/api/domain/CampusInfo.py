#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampusInfo(AlipayModel):
    address: Optional[str] = None
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    inst_name: Optional[str] = None
