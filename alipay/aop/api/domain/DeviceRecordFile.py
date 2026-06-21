#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DeviceRecordFile(AlipayModel):
    records_type: Optional[str] = None
    records_value: Optional[str] = None
