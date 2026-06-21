#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportSummaryInfo(AlipayModel):
    image_id_list: Optional[str] = None
    inconsistent_text: Optional[str] = None
    product_real_image_id_list: Optional[str] = None
    text: Optional[str] = None
