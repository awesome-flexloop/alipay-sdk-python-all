#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketShopSummaryBatchqueryModel(AlipayModel):
    biz_channel: Optional[str] = None
    brand_name: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    op_role: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    province_code: Optional[str] = None
    query_type: Optional[str] = None
    related_partner_id: Optional[str] = None
    shop_id: Optional[str] = None
    shop_status: Optional[str] = None
