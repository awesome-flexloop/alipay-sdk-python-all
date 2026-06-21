#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniMessageTemplatelibBatchqueryModel(AlipayModel):
    has_push: Optional[str] = None
    industry_code: Optional[str] = None
    industry_scenario: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    scene_rule: Optional[str] = None
