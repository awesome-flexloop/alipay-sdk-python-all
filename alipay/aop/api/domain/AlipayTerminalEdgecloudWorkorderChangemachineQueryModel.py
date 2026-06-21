#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTerminalEdgecloudWorkorderChangemachineQueryModel(AlipayModel):
    device_category_names: Optional[str] = None
    finish_time_from_date: Optional[str] = None
    finish_time_to_date: Optional[str] = None
