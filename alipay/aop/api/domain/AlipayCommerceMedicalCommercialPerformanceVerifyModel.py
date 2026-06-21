#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.VerifyLogisticsDetail import VerifyLogisticsDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialPerformanceVerifyModel(AlipayModel):
    biz_order_id: Optional[str] = None
    biz_url: Optional[str] = None
    biz_url_type: Optional[str] = None
    buyer_id: Optional[str] = None
    consume_time: Optional[str] = None
    open_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_product_id: Optional[str] = None
    special_biz_info: Optional[str] = None
    status: Optional[str] = None
    total_count: Optional[str] = None
    usage_count: Optional[str] = None
    verify_logistics_detail: Optional[VerifyLogisticsDetail] = None
    verify_type: Optional[str] = None
