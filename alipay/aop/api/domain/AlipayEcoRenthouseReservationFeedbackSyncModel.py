#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseReservationFeedbackSyncModel(AlipayModel):
    audit_comment: Optional[str] = None
    final_look_time: Optional[str] = None
    looker_name: Optional[str] = None
    looker_phone: Optional[str] = None
    out_biz_no: Optional[str] = None
    reservation_no: Optional[str] = None
    reserve_status: Optional[str] = None
    room_code: Optional[str] = None
