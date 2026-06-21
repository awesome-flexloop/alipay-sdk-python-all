#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniResourceDataQueryModel(AlipayModel):
    plugin_id: Optional[str] = None
    report_date: Optional[str] = None
    resource_id: Optional[str] = None
