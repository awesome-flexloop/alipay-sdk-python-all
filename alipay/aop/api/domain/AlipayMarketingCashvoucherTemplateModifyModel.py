#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCashvoucherTemplateModifyModel(AlipayModel):
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    slogan: Optional[str] = None
    template_id: Optional[str] = None
    voucher_valid_period: Optional[str] = None
