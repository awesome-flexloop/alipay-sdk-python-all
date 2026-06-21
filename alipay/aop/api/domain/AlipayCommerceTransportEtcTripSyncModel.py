#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.HighwaySceneData import HighwaySceneData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcTripSyncModel(AlipayModel):
    advance_status: Optional[str] = None
    highway_data: Optional[HighwaySceneData] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    seller_id: Optional[str] = None
    total_amount: Optional[str] = None
    trade_no: Optional[str] = None
    trade_status: Optional[str] = None
    uid: Optional[str] = None
