#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ServiceUsedMetric(AlipayModel):
    service_name: Optional[str] = None
    service_used_cnt: Optional[str] = None
