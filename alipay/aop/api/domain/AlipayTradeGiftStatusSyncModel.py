#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeGiftStatusSyncModel(AlipayModel):
    gift_status: Optional[str] = None
    giver_open_id: Optional[str] = None
    giver_tb_open_id: Optional[str] = None
    giver_tb_user_id: Optional[str] = None
    giver_user_id: Optional[str] = None
    present_session_id: Optional[str] = None
    recipient_open_id: Optional[str] = None
    recipient_user_id: Optional[str] = None
    tb_og_id: Optional[str] = None
    tb_order_id: Optional[str] = None
    ut_sk: Optional[str] = None
    wx_js_min_version: Optional[str] = None
