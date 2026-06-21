#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducatePeriodInfoBatchqueryModel(AlipayModel):
    inst_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    period_id: Optional[str] = None
    period_name: Optional[str] = None
