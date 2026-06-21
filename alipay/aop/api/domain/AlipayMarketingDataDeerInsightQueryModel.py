#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingDataDeerInsightQueryModel(AlipayModel):
    alias: Optional[str] = None
    app: Optional[str] = None
    auth: Optional[str] = None
    force: Optional[str] = None
    force_update: Optional[str] = None
    group_domain: Optional[str] = None
    insight_domain: Optional[str] = None
    params: Optional[str] = None
    system: Optional[str] = None
