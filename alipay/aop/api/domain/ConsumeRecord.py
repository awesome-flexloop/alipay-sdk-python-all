#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FundItem import FundItem
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ConsumeRecord(AlipayModel):
    alipay_order_no: Optional[str] = None
    biz_state: Optional[str] = None
    biz_state_desc: Optional[str] = None
    consume_fee: Optional[str] = None
    delete_type: Optional[str] = None
    fund_items: Optional[List[FundItem]] = None
    gmt_biz_create: Optional[str] = None
    gmt_biz_modified: Optional[str] = None
    in_out: Optional[str] = None
    merchant_order_no: Optional[str] = None
    open_id: Optional[str] = None
    opposite_logo: Optional[str] = None
    opposite_name: Optional[str] = None
    owner_card_no: Optional[str] = None
    owner_logon_id: Optional[str] = None
    owner_name: Optional[str] = None
    refund: Optional[str] = None
