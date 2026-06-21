#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MonitorFilter(AlipayModel):
    cdn_domain_names: Optional[str] = None
    collections: Optional[str] = None
    function_name: Optional[str] = None
    mongodb_operation: Optional[str] = None
    oss_operation: Optional[str] = None
