#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessMallPointsNotifyModel(AlipayModel):
    buyer_id: Optional[str] = None
    buyer_open_id: Optional[str] = None
    earn_points: Optional[str] = None
    no_points_remarks: Optional[str] = None
    obtain_points: Optional[str] = None
    points_update_time: Optional[str] = None
    total_points: Optional[str] = None
    trade_no: Optional[str] = None
