#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataMallIndicatorQueryModel(AlipayModel):
    begin_date: Optional[str] = None
    biz_type: Optional[str] = None
    end_date: Optional[str] = None
    ext_info: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
