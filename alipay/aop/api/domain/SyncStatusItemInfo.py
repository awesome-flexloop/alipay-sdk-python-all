#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SyncStatusItemInfo(AlipayModel):
    appointment_end_time: Optional[str] = None
    appointment_start_time: Optional[str] = None
    image_type: Optional[str] = None
    image_url: Optional[str] = None
    item_code: Optional[str] = None
    item_name: Optional[str] = None
    item_status: Optional[str] = None
    pdf_url: Optional[str] = None
    report_time: Optional[str] = None
