#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Contact import Contact
from alipay.aop.api.domain.Passengers import Passengers
from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.domain.ScenicTicketInfo import ScenicTicketInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderOrderinfoSyncModel(AlipayModel):
    amount: Optional[str] = None
    buyer_id: Optional[str] = None
    contact: Optional[List[Contact]] = None
    discount_amount: Optional[str] = None
    ext_info: Optional[List[ScenicExtInfo]] = None
    open_id: Optional[str] = None
    order_character: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_link: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    outer_order_id: Optional[str] = None
    outer_scenic_id: Optional[str] = None
    partner_id: Optional[str] = None
    passengers: Optional[List[Passengers]] = None
    pay_amount: Optional[str] = None
    payment_method: Optional[str] = None
    payment_status: Optional[str] = None
    refund_amout: Optional[str] = None
    refund_count: Optional[str] = None
    refund_fee: Optional[str] = None
    refund_fee_type: Optional[str] = None
    refund_status: Optional[str] = None
    refund_time: Optional[str] = None
    scenic_app_id: Optional[str] = None
    source: Optional[str] = None
    source_system: Optional[str] = None
    ticket_info: Optional[List[ScenicTicketInfo]] = None
    trade_no: Optional[str] = None
    update_msg: Optional[str] = None
