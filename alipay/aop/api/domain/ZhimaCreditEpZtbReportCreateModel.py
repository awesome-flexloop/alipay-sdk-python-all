#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpZtbReportCreateModel(AlipayModel):
    bid_type: Optional[str] = None
    bidder_ep_cert_no: Optional[str] = None
    bidder_ep_name: Optional[str] = None
    bidding_ep_cert_no: Optional[str] = None
    bidding_ep_name: Optional[str] = None
    customer_id: Optional[str] = None
    heading_object: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    pack_type: Optional[str] = None
    project_area_code: Optional[str] = None
    project_area_desc: Optional[str] = None
    project_budget: Optional[str] = None
    project_name: Optional[str] = None
    report_amount: Optional[str] = None
    scene_code: Optional[str] = None
    text_object: Optional[str] = None
