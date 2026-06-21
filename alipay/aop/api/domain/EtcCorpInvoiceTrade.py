#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EtcInoviceTradeList import EtcInoviceTradeList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EtcCorpInvoiceTrade(AlipayModel):
    apply_id: Optional[str] = None
    apply_status: Optional[str] = None
    card_id: Optional[str] = None
    end_address: Optional[str] = None
    end_time: Optional[str] = None
    highway_fee: Optional[str] = None
    invoice_status: Optional[str] = None
    plate_color: Optional[str] = None
    plate_no: Optional[str] = None
    start_address: Optional[str] = None
    start_time: Optional[str] = None
    trade_list: Optional[List[EtcInoviceTradeList]] = None
    waybill_fee: Optional[str] = None
    waybill_no: Optional[str] = None
