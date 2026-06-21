#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderVoucherReceiveInfo import OrderVoucherReceiveInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherReceiveModel(AlipayModel):
    receive_info_list: Optional[List[OrderVoucherReceiveInfo]] = None
    send_merchant_id: Optional[str] = None
    send_merchant_open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
