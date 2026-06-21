#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserGamecenterIncrementgameactionSubmitModel(AlipayModel):
    action_code: Optional[str] = None
    action_finish_channel: Optional[str] = None
    action_finish_date: Optional[str] = None
    alipay_user_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
