#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RealtimeQcDialog import RealtimeQcDialog
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RealtimeTextQc(AlipayModel):
    current_time: Optional[str] = None
    dialog_id: Optional[str] = None
    realtime_qc_dialog: Optional[RealtimeQcDialog] = None
    role: Optional[str] = None
    service_source: Optional[str] = None
    start_time: Optional[str] = None
    text: Optional[str] = None
