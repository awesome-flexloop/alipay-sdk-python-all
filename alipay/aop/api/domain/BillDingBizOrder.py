#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillDingBizOrder(AlipayModel):
    amount: Optional[str] = None
    biz_trans_id: Optional[str] = None
    biz_type: Optional[str] = None
    biz_type_desc: Optional[str] = None
    detail_state_desc: Optional[str] = None
    detail_title: Optional[str] = None
    direction: Optional[str] = None
    gmt_finish: Optional[str] = None
    id: Optional[str] = None
    list_title: Optional[str] = None
    login_id: Optional[str] = None
    marketing_amount: Optional[str] = None
    opp_login_id: Optional[str] = None
    opp_nick_name: Optional[str] = None
    opp_user_name: Optional[str] = None
    order_id: Optional[str] = None
    out_order_no: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    title: Optional[str] = None
    user_name: Optional[str] = None
