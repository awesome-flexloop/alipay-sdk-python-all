#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExtUserInfo import ExtUserInfo
from alipay.aop.api.domain.OrderDetail import OrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeMergePrecreateModel(AlipayModel):
    ext_user_info: Optional[ExtUserInfo] = None
    order_details: Optional[List[OrderDetail]] = None
    out_merge_no: Optional[str] = None
    time_expire: Optional[str] = None
    timeout_express: Optional[str] = None
