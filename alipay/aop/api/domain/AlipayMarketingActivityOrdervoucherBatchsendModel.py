#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ActivitySendVoucherInfo import ActivitySendVoucherInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityOrdervoucherBatchsendModel(AlipayModel):
    activity_send_voucher_info_list: Optional[List[ActivitySendVoucherInfo]] = None
    biz_dt: Optional[str] = None
    open_id: Optional[str] = None
    promo_trace_info: Optional[str] = None
    trade_channel: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
