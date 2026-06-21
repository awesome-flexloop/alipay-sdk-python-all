#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LivePlayRightDetail import LivePlayRightDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentLivePlayRightTriggerModel(AlipayModel):
    alipay_live_id: Optional[str] = None
    anchor_public_id: Optional[str] = None
    award_id: Optional[str] = None
    deliver_type: Optional[str] = None
    domain: Optional[str] = None
    out_biz_id: Optional[str] = None
    right_detail: Optional[LivePlayRightDetail] = None
    right_type: Optional[str] = None
    user_public_id: Optional[str] = None
