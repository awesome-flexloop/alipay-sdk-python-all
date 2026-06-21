#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcInoviceRepeatTradeList(AlipayModel):
    allowance: Optional[str] = None
    consumer_trans_type: Optional[str] = None
    end_station_name: Optional[str] = None
    end_time: Optional[str] = None
    invoice_progress_status: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    start_station_name: Optional[str] = None
    start_time: Optional[str] = None
    total_amount: Optional[str] = None
