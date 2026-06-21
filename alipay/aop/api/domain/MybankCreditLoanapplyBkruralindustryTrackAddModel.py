#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyBkruralindustryTrackAddModel(AlipayModel):
    business_no: Optional[str] = None
    channel: Optional[str] = None
    identity_type: Optional[str] = None
    open_id: Optional[str] = None
    request_id: Optional[str] = None
    scene: Optional[str] = None
    track_data: Optional[str] = None
    uid: Optional[str] = None
