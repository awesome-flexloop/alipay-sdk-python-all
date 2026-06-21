#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseMarketingDataBillBatchqueryModel(AlipayModel):
    biz_code: Optional[str] = None
    data_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    pay_date: Optional[str] = None
