#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiPaysceneMarketingTriggerModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_no: Optional[str] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    event_code: Optional[str] = None
    event_type: Optional[str] = None
    open_id: Optional[str] = None
    trade_no: Optional[str] = None
    trans_date: Optional[str] = None
