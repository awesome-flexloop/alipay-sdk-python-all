#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMallRulelimitBatchqueryModel(AlipayModel):
    biz_rule_id: Optional[str] = None
    mall_id: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    rule_scene: Optional[str] = None
