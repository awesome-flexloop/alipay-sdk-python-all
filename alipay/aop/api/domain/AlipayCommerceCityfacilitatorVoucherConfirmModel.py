#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCityfacilitatorVoucherConfirmModel(AlipayModel):
    amount: Optional[str] = None
    biz_info_ext: Optional[str] = None
    biz_request_id: Optional[str] = None
    city_code: Optional[str] = None
    end_station: Optional[str] = None
    exchange_ids: Optional[str] = None
    operate_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    quantity: Optional[str] = None
    seller_id: Optional[str] = None
    start_station: Optional[str] = None
    ticket_no: Optional[str] = None
    ticket_price: Optional[str] = None
    ticket_type: Optional[str] = None
    trade_no: Optional[str] = None
