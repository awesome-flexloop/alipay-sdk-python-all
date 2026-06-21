#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivityBean import ActivityBean
from alipay.aop.api.domain.CodeExtBean import CodeExtBean
from alipay.aop.api.domain.ItemOrderBean import ItemOrderBean
from alipay.aop.api.domain.RequireBean import RequireBean
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderBean(AlipayModel):
    activity_list: Optional[List[ActivityBean]] = None
    claim_code: Optional[str] = None
    code_ext: Optional[CodeExtBean] = None
    create_time: Optional[str] = None
    item_order_list: Optional[List[ItemOrderBean]] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    order_status_desc: Optional[str] = None
    order_timeout: Optional[str] = None
    out_biz_type: Optional[str] = None
    real_price: Optional[str] = None
    require_info_list: Optional[List[RequireBean]] = None
    shop_id: Optional[str] = None
    table_no: Optional[str] = None
    timeout_stamp: Optional[str] = None
    total_price: Optional[str] = None
    trade_no: Optional[str] = None
