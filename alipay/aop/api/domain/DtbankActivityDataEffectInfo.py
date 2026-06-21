#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtbankActivityDataEffectInfo(AlipayModel):
    avg_order_write_off_discount_amt: Optional[str] = None
    avg_user_write_off_discount_amt: Optional[str] = None
    data_update_time: Optional[str] = None
    total_camp_refund_amt: Optional[str] = None
    total_expire_amt: Optional[str] = None
    total_expire_cnt: Optional[str] = None
    total_order_refund_cnt: Optional[str] = None
    total_receive_amt: Optional[str] = None
    total_receive_times: Optional[str] = None
    total_receive_user_cnt: Optional[str] = None
    total_write_off_discount_amt: Optional[str] = None
    total_write_off_order_cnt: Optional[str] = None
    total_write_off_user_cnt: Optional[str] = None
