#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ETCTripItemDto import ETCTripItemDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcSettlementApplyModel(AlipayModel):
    biz_agreement_no: Optional[str] = None
    car_type: Optional[str] = None
    end_station_name: Optional[str] = None
    end_time: Optional[str] = None
    etc_trip_item_list: Optional[List[ETCTripItemDto]] = None
    memo: Optional[str] = None
    out_order_id: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    replenish_deduct: Optional[str] = None
    seller_id: Optional[str] = None
    start_station_name: Optional[str] = None
    start_time: Optional[str] = None
    sub_scene: Optional[str] = None
    sub_type: Optional[str] = None
    subject: Optional[str] = None
    total_amount: Optional[str] = None
