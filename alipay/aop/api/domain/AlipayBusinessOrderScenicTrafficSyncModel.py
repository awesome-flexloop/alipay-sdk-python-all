#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.domain.ScenicTrafficTicketInfo import ScenicTrafficTicketInfo
from alipay.aop.api.domain.ScenicTrafficUserInfo import ScenicTrafficUserInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderScenicTrafficSyncModel(AlipayModel):
    amount: Optional[str] = None
    app_name: Optional[str] = None
    appid: Optional[str] = None
    contact: Optional[ScenicTrafficUserInfo] = None
    discount_amount: Optional[str] = None
    ext_info: Optional[ScenicExtInfo] = None
    ext_infos: Optional[List[ScenicExtInfo]] = None
    open_id: Optional[str] = None
    order_create_time: Optional[str] = None
    order_id: Optional[str] = None
    order_link: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_pay_time: Optional[str] = None
    order_source: Optional[str] = None
    order_status: Optional[str] = None
    outer_order_id: Optional[str] = None
    pay_amount: Optional[str] = None
    payment_method: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_status: Optional[str] = None
    refund_ticket_num: Optional[str] = None
    refund_time: Optional[str] = None
    ticket_info: Optional[List[ScenicTrafficTicketInfo]] = None
    trade_no: Optional[str] = None
    uid: Optional[str] = None
