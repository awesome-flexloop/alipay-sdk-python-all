#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VoucherTemplateInfo import VoucherTemplateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MarketActivityInfo(AlipayModel):
    activity_id: Optional[str] = None
    activity_name: Optional[str] = None
    brand_logo: Optional[str] = None
    brand_name: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    status: Optional[str] = None
    voucher_infos: Optional[List[VoucherTemplateInfo]] = None
