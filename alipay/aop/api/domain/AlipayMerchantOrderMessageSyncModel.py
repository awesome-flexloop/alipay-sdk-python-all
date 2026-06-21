#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BizUnitInfo import BizUnitInfo
from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.domain.PriceInformation import PriceInformation
from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderMessageSyncModel(AlipayModel):
    actual_amount: Optional[List[PriceInformation]] = None
    alipay_trade_no: Optional[str] = None
    biz_order_no: Optional[str] = None
    biz_type: Optional[str] = None
    biz_unit_info: Optional[BizUnitInfo] = None
    buyer: Optional[UserIdentity] = None
    callback_url: Optional[str] = None
    create_time: Optional[str] = None
    deliver_status: Optional[str] = None
    deliver_status_desc: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    external_buyer: Optional[UserIdentity] = None
    external_order_no: Optional[str] = None
    external_seller: Optional[UserIdentity] = None
    item_title: Optional[str] = None
    modify_time: Optional[str] = None
    order_amount: Optional[List[PriceInformation]] = None
    order_status: Optional[str] = None
    order_status_desc: Optional[str] = None
    partner_id: Optional[str] = None
    pay_status: Optional[str] = None
    pay_status_desc: Optional[str] = None
    pay_time: Optional[str] = None
    refund_status: Optional[str] = None
    refund_status_desc: Optional[str] = None
    seller: Optional[UserIdentity] = None
    source: Optional[str] = None
    sub_biz_type: Optional[str] = None
    system_name: Optional[str] = None
