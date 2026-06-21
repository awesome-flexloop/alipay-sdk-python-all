#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TourVoucherDetail import TourVoucherDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TourOrderSyncDetail(AlipayModel):
    biz_source_num: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    name: Optional[str] = None
    order_amount: Optional[str] = None
    order_info: Optional[str] = None
    order_status: Optional[str] = None
    out_biz_no: Optional[str] = None
    project_id: Optional[str] = None
    scene_type: Optional[str] = None
    tele_no: Optional[str] = None
    tour_voucher_list: Optional[List[TourVoucherDetail]] = None
    trade_no: Optional[str] = None
