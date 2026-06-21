#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchProductOrientedRuleOpenApi(AlipayModel):
    client_platform: Optional[str] = None
    end_version: Optional[str] = None
    start_version: Optional[str] = None
